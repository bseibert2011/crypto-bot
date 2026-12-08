from datetime import datetime, timedelta, timezone

import pytest

from bot.lab import engine, signals
from bot.lab.shorts import LabLedger, flip, mirror
from bot.lab.variants import params_for
from tests.test_core import P

T0 = datetime(2026, 12, 8, 12, 0, tzinfo=timezone.utc)
SP = params_for({"id": "X", "set": {"side": "short"}}, P, {})


def test_short_uses_futures_fee_and_funding():
    assert SP["fee"] == 0.0005 and SP["funding_per_hour"] > 0 and params_for({"id": "X", "set": {}}, P, {})["fee"] == P["fee"]


def test_short_makes_money_when_price_falls_and_loses_when_it_rises():
    led = LabLedger.fresh(P)
    led.open_short("SOL/USD", 100.0, 200.0, 105.0, T0, SP)
    assert led.cash == 300 and led.tradable({"SOL/USD": 99.9}) == pytest.approx(500, abs=0.5)
    t = led.sell("SOL/USD", 90.0, "trail", T0 + timedelta(hours=10), SP)
    assert t["side"] == "cover" and t["pnl"] == pytest.approx(200 * 0.0995, rel=0.05)      # about +10%
    assert t["funding"] > 0 and led.vault == pytest.approx(t["pnl"] / 2)
    led.open_short("SOL/USD", 100.0, 200.0, 105.0, T0, SP)
    t = led.sell("SOL/USD", 300.0, "stop", T0 + timedelta(hours=1), SP)
    assert t["pnl"] == pytest.approx(-200)                                                  # never loses more than the stake


def c(i, o, h, l, cl, v=100):
    return {"t": (T0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": h, "l": l, "c": cl, "v": v}


def mk(base, bid=100.0):
    return {"DOGE/USD": {"bid": bid, "ask": bid * 1.001, "atr": 2.0, "trend": False, "frac": 1.0,
                         "b15": [c(0, 100, 100, 100, 100)], "base": base}}


SHORT = {"id": "S", "family": "random", "check_every": 5, "set": {}}


def sp(**kw):
    return {**SP, "rand_pct": 1.0, **kw}


def test_engine_opens_a_short_and_stops_out_when_price_rises():
    led = engine.fresh_book(P)
    t = engine.step(led, SHORT, sp(), T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True)
    assert t[0]["side"] == "short" and led.positions["DOGE/USD"]["stop"] > 100
    stop = led.positions["DOGE/USD"]["stop"]
    t = engine.step(led, SHORT, sp(), T0 + timedelta(minutes=5), mk([c(1, 100, stop + 1, 99.9, stop + 0.5)], stop), 0.0, False)
    assert t[0]["side"] == "cover" and t[0]["reason"] == "stop" and t[0]["pnl"] < 0
    assert t[0]["price"] == pytest.approx(stop * (1 + SP["slippage"]), rel=1e-6)


def test_trailing_stop_follows_the_price_down_and_locks_in_profit():
    led = engine.fresh_book(P)
    engine.step(led, SHORT, sp(), T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True)
    first = led.positions["DOGE/USD"]["stop"]
    px = 100.0
    for i in range(1, 12):                                       # steady slide
        px *= 0.985
        engine.step(led, SHORT, sp(), T0 + timedelta(minutes=5 * i), mk([c(i, px * 1.01, px * 1.012, px * 0.998, px)], px), 0.0, False)
    pos = led.positions["DOGE/USD"]
    assert pos["trailing"] and pos["stop"] < first and pos["stop"] < 100
    t = engine.step(led, SHORT, sp(), T0 + timedelta(minutes=60), mk([c(12, px, pos["stop"] * 1.02, px, pos["stop"] * 1.01)], px), 0.0, False)
    assert t[0]["side"] == "cover" and t[0]["reason"] == "trail" and t[0]["pnl"] > 0


def test_breakout_short_is_a_breakdown_below_the_low_on_volume():
    bars = [c(i, 100, 101, 99, 100) for i in range(30)] + [c(30, 100, 100, 95, 95.5, v=300)]
    m = {"b15": bars, "frac": 1.0, "trend": False, "bid": 95.5, "ask": 95.6, "smart": []}
    mm, b4, bt = mirror(m, -0.01, False)
    assert signals.breakout({**mm, "btc_4h": b4, "btc_trend": bt}, P) is not None
    up = [c(i, 100, 101, 99, 100) for i in range(30)] + [c(30, 100, 105, 100, 104.5, v=300)]
    mu, b4, bt = mirror({**m, "b15": up, "trend": True}, 0.0, True)
    assert signals.breakout({**mu, "btc_4h": b4, "btc_trend": bt}, P) is None


def test_flip_keeps_candles_sane():
    f = flip(c(0, 100, 110, 90, 95))
    assert f["h"] == pytest.approx(1 / 90) and f["l"] == pytest.approx(1 / 110) and f["l"] <= min(f["o"], f["c"]) <= f["h"]


def test_short_follow_top_traders_reads_their_shorts_as_signals():
    ev = [{"ts": (T0 - timedelta(minutes=5)).isoformat(), "trader": "a", "symbol": "SOL/USD", "action": "sell", "usd": 90000}]
    mm, _, _ = mirror({"b15": [], "smart": ev, "trend": None}, None, None)
    assert signals.smart_money({**mm, "now": T0}, {"sm_traders": 1, "sm_usd": 25000, "sm_window": 30}) is not None


def test_shorts_run_in_the_past_test():
    from bot.lab import backtest
    from tests.test_lab import walk
    n = 288 * 16
    m = {"BTC/USD": walk(n, 1, 60000), "DOGE/USD": walk(n, 2, pump_every=150), "SOL/USD": walk(n, 4, 150)}
    v = [{"id": "SH", "name": "short random", "family": "random", "check_every": 5, "set": {"side": "short", "rand_pct": 0.02}},
         {"id": "LG", "name": "long random", "family": "random", "check_every": 5, "set": {"rand_pct": 0.02}}]
    out = backtest.run_backtest(m, P, variants=v)
    r = {x["id"]: x for x in out["results"]}
    assert r["SH"]["closed"] > 5 and any(t["side"] == "cover" for t in out["trades"]["SH"])
    assert r["SH"]["return_pct"] < r["LG"]["return_pct"]           # this test market drifts up: shorting it loses


def test_live_stop_check_handles_shorts(tmp_path):
    import json
    from bot.lab import live
    sp_ = tmp_path / "s.json"
    sp_.write_text(json.dumps({"strategies": [{"id": "S", "name": "s", "family": "random", "check_every": 5, "set": {"side": "short"}, "status": "active"}]}))
    lab = live.Lab(tmp_path / "live", sp_)
    lab.books["S"].open_short("DOGE/USD", 1.0, 100.0, 1.05, T0, SP)

    class Q:
        def __init__(self, mid):
            self.mid = mid

        def latest_quotes(self, syms):
            return {s: {"ap": self.mid * 1.0005, "bp": self.mid * 0.9995} for s in syms}
    assert lab.stop_check(Q(1.02), T0) == []                       # still under its stop
    got = lab.stop_check(Q(1.06), T0 + timedelta(minutes=1))
    assert got[0]["side"] == "cover" and got[0]["pnl"] < 0
