"""The raw signal test (Brandon, 2026-12-09): every signal scored on its own, without the lab's account rules, so the
rules can't hide a winning idea."""
from datetime import timedelta

import pytest

from bot.lab import backtest, engine, manage, rawsignals
from bot.lab.variants import EXTRA_SETTINGS
from tests.test_core import P
from tests.test_lab import market  # noqa: F401  (the 16-day test market fixture)
from tests.test_shorts import SP, T0, c

FIVE = timedelta(minutes=5)
EX = {**P, "trail_start_r": 99, "take_profit_r": 2.0, "time_stop_hours": 2, "time_stop_min_gain": 1.0,
      "fee": 0.001, "slippage": 0.0}


def path(prices, start=0):
    """5-minute candles: each (low, high, close) from the given list, opening at the previous close."""
    bars, prev = [], prices[0][2]
    for i, (lo, hi, cl) in enumerate(prices):
        bars.append(c(start + i, prev, hi, lo, cl))
        prev = cl
    return bars, [engine.parse(b["t"]) for b in bars]


def sig(t=T0, side="long", price=100.0, stop=95.0, sym="X/USD"):
    return {"t": t, "sym": sym, "side": side, "price": price, "stop": stop, "atr": 1.0}


def test_a_signal_hits_its_target_and_pays_costs():
    bars, ts = path([(99, 101, 100), (99, 111, 110)])                 # risk 5%: target 2R = 110
    r = rawsignals.simulate(sig(), bars, ts, EX)
    assert r["gross"] == pytest.approx(0.10) and r["net"] == pytest.approx(0.10 - 0.002)
    assert r["t1"] == T0 + 2 * FIVE


def test_a_signal_is_stopped_or_times_out():
    bars, ts = path([(99, 101, 100), (94, 100, 95)])
    assert rawsignals.simulate(sig(), bars, ts, EX)["gross"] == pytest.approx(-0.05)
    bars, ts = path([(99.5, 101, 100.5)] * 40)                        # drifts: sold at the 2-hour limit
    r = rawsignals.simulate(sig(), bars, ts, EX)
    assert r["gross"] == pytest.approx(0.005) and r["t1"] == T0 + timedelta(hours=2)
    bars, ts = path([(99.5, 101, 100.5)] * 5)                         # prices end before it closes: not counted
    assert rawsignals.simulate(sig(), bars, ts, EX) is None


def test_a_short_signal_wins_when_the_price_falls():
    bars, ts = path([(99, 101, 100), (89, 100, 90)])                  # short at 100, stop 105 (5%)
    r = rawsignals.simulate(sig(side="short", stop=105.0), bars, ts, EX)
    assert r["gross"] > 0.08                                         # covered at the 2R target (~90.9)


def test_only_candles_from_the_signal_on_are_used():
    before, _ = path([(10, 500, 100)] * 6)                            # wild candles before the signal
    after, _ = path([(99, 101, 100), (99, 111, 110)], start=6)
    bars = before + after
    ts = [engine.parse(b["t"]) for b in bars]
    r = rawsignals.simulate(sig(t=T0 + 6 * FIVE), bars, ts, EX)
    assert r["gross"] == pytest.approx(0.10)


class FakeCoin:
    def __init__(self, bars):
        self.b5, self.t5 = bars, [engine.parse(b["t"]) for b in bars]


def test_one_raw_trade_per_coin_at_a_time():
    bars, _ = path([(99, 101, 100)] * 2 + [(99, 111, 110)] + [(109, 111, 110)] * 40)
    coins = {"X/USD": FakeCoin(bars), "Y/USD": FakeCoin(bars)}
    sigs = [sig(t=T0), sig(t=T0 + FIVE), sig(t=T0, sym="Y/USD"),                  # the repeat at T0+5m is the same setup
            sig(t=T0 + 4 * FIVE, price=110.0, stop=104.5)]                     # after the first closed: a new trade
    out = rawsignals.run(sigs, coins, EX)
    assert len(out) == 3


def test_engine_records_signals_the_account_rules_skip():
    s = {"id": "R", "family": "random", "check_every": 5, "set": {}}
    p = {**P, "rand_pct": 1.0, "max_positions": 1}
    m = {sym: {"bid": 100.0, "ask": 100.1, "atr": 2.0, "trend": False, "frac": 1.0,
               "b15": [c(0, 100, 100, 100, 100)], "base": [c(0, 100, 100.2, 99.8, 100)]} for sym in ("A/USD", "B/USD")}
    led, raw = engine.fresh_book(p), []
    t = engine.step(led, s, p, T0, m, 0.0, True, raw=raw)
    assert len(t) == 1 and len(raw) == 2                     # one slot: one trade, but both signals recorded
    assert all(r["stop"] < r["price"] for r in raw)
    assert engine.step(engine.fresh_book(p), s, p, T0, m, 0.0, True) and True   # without a raw list: unchanged
    led2, raw2 = engine.fresh_book(SP), []
    engine.step(led2, s, {**SP, "rand_pct": 1.0, "max_positions": 1}, T0, m, 0.0, True, raw=raw2)
    assert raw2 and all(r["side"] == "short" and r["stop"] > r["price"] for r in raw2)


def _raw(net, check, trades=60, pf=1.5):
    return {"trades": trades, "net": net, "check": check, "check_n": 20, "pf": pf, "wins_raw": net > 0 and check > 0 and pf >= 1.1}


def test_hidden_winner_needs_to_beat_random_and_to_have_lost_in_its_run():
    res = [{"id": "Y", "return_pct": -30, "raw": _raw(-0.5, -0.4)},
           {"id": "H", "return_pct": -5, "raw": _raw(0.4, 0.3)},             # wins raw, lost in its run: hidden
           {"id": "W", "return_pct": 12, "raw": _raw(0.4, 0.3)},             # wins both ways: nothing hidden
           {"id": "L", "return_pct": -5, "raw": _raw(-0.6, 0.1, pf=0.9)}]    # no better than random: the idea is the problem
    rawsignals.mark(res)
    assert [r["raw"]["hidden"] for r in res] == [False, True, False, False]
    assert res[1]["raw"]["beats_random"] and not res[3]["raw"]["beats_random"]


def test_hidden_winners_get_a_version_with_more_room():
    act = [{"id": "H", "name": "h", "family": "breakout", "check_every": 15, "set": {"vol_mult": 2.5}},
           {"id": "N", "name": "n", "family": "breakout", "check_every": 15, "set": {}}]
    past = {"H": {"return_pct": -5, "raw": {**_raw(0.4, 0.3), "hidden": True, "taken_pct": 20, "random_net": -0.5}},
            "N": {"return_pct": -5, "raw": {**_raw(-0.4, -0.3), "hidden": False}}}
    out = manage.more_room(act, past, "2026-12-09", set())
    assert [x["parent"] for x in out] == ["H"] and out[0]["id"].startswith("MR")
    assert out[0]["set"]["vol_mult"] == 2.5 and out[0]["set"]["max_positions"] == 6 and out[0]["origin"] == "learned"
    assert set(out[0]["set"]) <= set(P) | EXTRA_SETTINGS


def test_past_test_reports_raw_signals(market):  # noqa: F811
    out = backtest.run_backtest(market, P, raw=True)
    rows = [r for r in out["results"] if (r.get("raw") or {}).get("trades")]
    assert rows and all(r["raw"]["trades"] >= 1 and r["raw"]["taken_pct"] <= 100 for r in rows)
    y = next(r for r in out["results"] if r["id"] == "Y")
    assert y["raw"]["trades"] >= y["closed"]                 # random control: at least as many raw trades as real ones
    assert "Every signal, no account rules" in "\n".join(rawsignals.section(out["results"]))
    plain = backtest.run_backtest(market, P)
    assert "raw" not in plain["results"][0]                  # off unless asked: the 2-year check runs without it
