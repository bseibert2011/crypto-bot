"""us_close_fade (panel 2026-12-09): the US-close fade on the big coins, and its placebo hours."""
from datetime import datetime, timedelta, timezone

from bot.lab import backtest, engine, signals
from bot.lab.shorts import mirror
from tests.test_core import P

UTC = timezone.utc


def candles(end, closes, step=15):
    """15-minute candles ending at `end` (UTC), one per close, oldest first."""
    n = len(closes)
    out, prev = [], closes[0]
    for i, c in enumerate(closes):
        t = end - timedelta(minutes=step * (n - i))
        out.append({"t": engine.iso(t), "o": prev, "h": max(prev, c), "l": min(prev, c), "c": c, "v": 100.0})
        prev = c
    return out


def snap(end, coin_move, btc_move, sym="ETH/USD"):
    """The market at `end`: flat, then the coin and Bitcoin moved this much over the last hour (4 candles)."""
    coin = candles(end, [100.0] * 6 + [100 * (1 + coin_move * k / 4) for k in range(1, 5)])
    btc = candles(end, [50000.0] * 6 + [50000 * (1 + btc_move * k / 4) for k in range(1, 5)])
    return {"b15": coin, "frac": 1.0, "now": end, "symbol": sym, "btc_b15": btc, "trend": True, "btc_4h": 0.0}


UC = {**P, "at_hour_et": 16, "w_min": 0.01, "b_min": 0.004, "stop_move_x": 1.5, "stop_min": 0.015, "stop_max": 0.04,
      "coins": ["BTC/USD", "ETH/USD", "SOL/USD", "XRP/USD"]}
WINTER = datetime(2026, 12, 8, 21, 0, tzinfo=UTC)          # Tuesday, 4 PM New York (EST)
SUMMER = datetime(2026, 7, 14, 20, 0, tzinfo=UTC)          # Tuesday, 4 PM New York (EDT)


def test_fires_at_the_us_close_only_and_knows_daylight_saving():
    assert signals.us_close_fade(snap(WINTER, -0.012, -0.005), UC) is not None
    assert signals.us_close_fade(snap(SUMMER, -0.012, -0.005), UC) is not None
    assert signals.us_close_fade(snap(WINTER - timedelta(hours=1), -0.012, -0.005), UC) is None     # 3 PM
    assert signals.us_close_fade(snap(SUMMER + timedelta(hours=1), -0.012, -0.005), UC) is None     # 5 PM in summer
    assert signals.us_close_fade(snap(WINTER + timedelta(minutes=15), -0.012, -0.005), UC) is None
    m = snap(WINTER, -0.012, -0.005)
    assert signals.us_close_fade({**m, "frac": 0.33}, UC) is None                                   # candle still forming
    placebo = {**UC, "at_hour_et": 11}
    assert signals.us_close_fade(snap(datetime(2026, 12, 8, 16, 0, tzinfo=UTC), -0.012, -0.005), placebo) is not None
    assert signals.us_close_fade(snap(datetime(2026, 12, 8, 7, 0, tzinfo=UTC), -0.012, -0.005), {**UC, "at_hour_et": 2}) is not None


def test_fires_live_when_the_next_candle_has_just_started():
    """The live lab looks at 4:00 PM and may already hold a few seconds of the 4:00-4:15 candle (frac small):
    the 3:45 candle is finished, so the signal must still fire, measured on the 3:45 candle's close."""
    m = snap(WINTER, -0.012, -0.005)
    nxt = {"t": engine.iso(WINTER), "o": 98.8, "h": 120.0, "l": 80.0, "c": 120.0, "v": 1.0}    # forming, ignored
    live = {**m, "b15": m["b15"] + [nxt], "frac": 1 / 15}
    assert signals.us_close_fade(live, UC) == signals.us_close_fade(m, UC)
    stale = {**m, "b15": m["b15"][:-1]}                     # the 3:45 candle hasn't arrived yet: no signal
    assert signals.us_close_fade(stale, UC) is None


def test_only_on_nyse_days():
    assert signals.us_close_fade(snap(datetime(2026, 12, 12, 21, 0, tzinfo=UTC), -0.012, -0.005), UC) is None   # Saturday
    assert signals.us_close_fade(snap(datetime(2026, 12, 25, 21, 0, tzinfo=UTC), -0.012, -0.005), UC) is None   # Christmas
    assert signals.us_close_fade(snap(datetime(2026, 11, 26, 21, 0, tzinfo=UTC), -0.012, -0.005), UC) is None   # Thanksgiving
    assert signals.nyse_open_day(datetime(2026, 11, 27).date())                                               # half day counts


def test_needs_the_coin_and_bitcoin_to_fall_enough_and_only_trades_its_coins():
    assert signals.us_close_fade(snap(WINTER, -0.012, -0.002), UC) is None          # Bitcoin barely moved
    assert signals.us_close_fade(snap(WINTER, -0.008, -0.006), UC) is None          # coin fell under 1%
    assert signals.us_close_fade(snap(WINTER, 0.012, 0.005), UC) is None            # a rise is for the short version
    assert signals.us_close_fade(snap(WINTER, -0.012, -0.005, "DOGE/USD"), UC) is None
    assert signals.us_close_fade(snap(WINTER, -0.012, -0.005, "DOGE/USD"), {**UC, "coins": None}) is not None
    m = snap(WINTER, -0.012, -0.005)
    m["b15"] = m["b15"][:-5] + m["b15"][-4:]                                         # the 3 PM candle is missing
    assert signals.us_close_fade(m, UC) is None


def test_short_version_fires_on_a_real_rise_seen_upside_down():
    short = {**UC, "side": "short"}
    for up, fires in ((0.0102, True), (-0.012, False), (0.009, False)):
        m = snap(WINTER, up, 0.005)
        mm, b4, bt = mirror(m, 0.0, True)                     # what the engine hands a short strategy
        mm = {**mm, "btc_b15": [signals_flip(b) for b in m["btc_b15"]], "now": WINTER, "symbol": "ETH/USD"}
        assert (signals.us_close_fade(mm, short) is not None) == fires, up
    # +1.0% real is -0.99% upside down: the real-price threshold is used, not the upside-down one
    m = snap(WINTER, 0.0100001, 0.005)
    mm = {**mirror(m, 0.0, True)[0], "btc_b15": [signals_flip(b) for b in m["btc_b15"]], "now": WINTER, "symbol": "ETH/USD"}
    assert signals.us_close_fade(mm, short) is not None


def signals_flip(b):
    from bot.lab.shorts import flip
    return flip(b)


def test_stop_is_one_and_a_half_times_the_move_within_limits():
    assert abs(signals.us_close_stop(snap(WINTER, -0.012, -0.005), UC) - 0.018) < 1e-9
    assert signals.us_close_stop(snap(WINTER, -0.05, -0.005), UC) == 0.04
    assert signals.us_close_stop(snap(WINTER, -0.006, -0.005), {**UC, "w_min": 0.005}) == 0.015


def five_min(start, days, path):
    """5-minute candles from `start`; path(t) gives the close at time t."""
    out, prev = [], None
    for i in range(int(days * 288)):
        t = start + timedelta(minutes=5 * i)
        c = path(t)
        o = prev or c
        out.append({"t": engine.iso(t), "o": o, "h": max(o, c) * 1.0001, "l": min(o, c) * 0.9999, "c": c, "v": 100.0})
        prev = c
    return out


def test_past_test_opens_at_the_close_with_its_own_stop_and_exits_by_target_or_time():
    start = datetime(2026, 12, 7, 0, 0, tzinfo=UTC)                       # Monday
    dip0, dip1 = datetime(2026, 12, 8, 20, 0, tzinfo=UTC), WINTER          # 3-4 PM New York on Tuesday

    def path(level, move, after):
        def f(t):
            if t < dip0:
                return level
            if t < dip1:
                return level * (1 + move * ((t - dip0) / timedelta(hours=1)))
            return level * (1 + move) * (1 + after(t - dip1))
        return f
    bounce = lambda dt: min(0.03, 0.03 * dt / timedelta(hours=1))         # +3% within the hour after: target hit
    flat = lambda dt: 0.0
    v = lambda vid, **kw: {"id": vid, "name": vid, "family": "us_close_fade", "check_every": 15,
                           "set": {"at_hour_et": 16, "w_min": 0.01, "b_min": 0.004, "stop_move_x": 1.5, "stop_min": 0.015,
                                   "stop_max": 0.04, "take_profit_r": 1.0, "trail_start_r": 99, "time_stop_hours": 4,
                                   "time_stop_min_gain": 1.0, "coins": ["BTC/USD", "ETH/USD"], **kw}}
    for after, reason in ((bounce, "target"), (flat, "time")):
        bars = {"BTC/USD": five_min(start, 3, path(50000.0, -0.006, after)), "ETH/USD": five_min(start, 3, path(3000.0, -0.015, after))}
        out = backtest.run_backtest(bars, P, variants=[v("UC1"), v("UC2", side="short")], warmup_days=1)
        tr = out["trades"]["UC1"]
        buys = [t for t in tr if t["side"] == "buy"]
        assert [(t["ts"][:16], t["symbol"]) for t in buys] == [("2026-12-08T21:00", "ETH/USD")]   # BTC fell under 1%
        eth = buys[0]
        w = 0.015 * 55 / 60                                                   # 3:00 close to the 3:55-4:00 candle's close
        assert abs(1 - eth["stop"] / eth["price"] - 1.5 * w) < 1e-6
        sell = next(t for t in tr if t["side"] == "sell" and t["symbol"] == "ETH/USD")
        assert sell["reason"] == reason
        assert out["trades"]["UC2"] == []                                    # prices fell: the short version waits


def test_past_test_shorts_a_rise_into_the_close():
    start, dip0 = datetime(2026, 12, 7, 0, 0, tzinfo=UTC), datetime(2026, 12, 8, 20, 0, tzinfo=UTC)
    up = lambda level, move: (lambda t: level if t < dip0 else level * (1 + move * min(1.0, (t - dip0) / timedelta(hours=1))))
    bars = {"BTC/USD": five_min(start, 3, up(50000.0, 0.006)), "ETH/USD": five_min(start, 3, up(3000.0, 0.015))}
    base = {"at_hour_et": 16, "w_min": 0.01, "b_min": 0.004, "stop_move_x": 1.5, "stop_min": 0.015, "stop_max": 0.04,
            "take_profit_r": 1.0, "trail_start_r": 99, "time_stop_hours": 4, "time_stop_min_gain": 1.0}
    vs = [{"id": "L", "name": "l", "family": "us_close_fade", "check_every": 15, "set": base},
          {"id": "S", "name": "s", "family": "us_close_fade", "check_every": 15, "set": {**base, "side": "short"}}]
    out = backtest.run_backtest(bars, P, variants=vs, warmup_days=1)
    assert out["trades"]["L"] == []
    sh = [t for t in out["trades"]["S"] if t["side"] == "short"]
    assert [(t["ts"][:16], t["symbol"]) for t in sh] == [("2026-12-08T21:00", "ETH/USD")]
    w = 0.015 * 55 / 60
    assert abs(sh[0]["stop"] / sh[0]["price"] - 1 - 1.5 * w) < 1e-6           # 1.5x the real rise
    assert next(t for t in out["trades"]["S"] if t["side"] == "cover")["reason"] == "time"
