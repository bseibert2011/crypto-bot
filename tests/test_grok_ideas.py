from datetime import timedelta

import pytest

from bot.lab import engine
from bot.lab.variants import active, params_for
from bot.ledger import manage_position
from tests.test_core import P, T0, bar
from tests.test_shorts import SP, c, mk


def pos(entry=100.0, stop=95.0):
    led = engine.fresh_book(P)
    p = {**P, "slippage": 0.0, "fee": 0.0}
    led.buy("X/USD", entry, 100.0, stop, T0, p)
    return led.positions["X/USD"]


def test_take_profit_sells_at_the_target():
    p = {**P, "take_profit_r": 2.5, "trail_start_r": 99}
    ps = pos()                                                    # risk 5% -> target +12.5%
    assert manage_position(ps, [bar(1, 100, 112, 99, 111)], 1.0, T0 + timedelta(minutes=30), p) is None
    ex = manage_position(ps, [bar(2, 111, 113, 110, 112)], 1.0, T0 + timedelta(minutes=45), p)
    assert ex == {"price": pytest.approx(112.5), "reason": "target"}


def test_stop_is_checked_before_the_target_in_the_same_candle():
    p = {**P, "take_profit_r": 2.5, "trail_start_r": 99}
    ex = manage_position(pos(), [bar(1, 100, 120, 90, 100)], 1.0, T0 + timedelta(minutes=30), p)
    assert ex["reason"] == "stop"


def test_contest_rules_have_no_target():
    ex = manage_position(pos(), [bar(1, 100, 150, 99, 149)], 1.0, T0 + timedelta(minutes=30), P)
    assert ex is None or ex["reason"] != "target"


def test_short_target_is_hit_when_price_falls_far_enough():
    led = engine.fresh_book(P)
    s = {"id": "S", "family": "random", "check_every": 5, "set": {}}
    p = {**SP, "rand_pct": 1.0, "take_profit_r": 1.0, "trail_start_r": 99}
    engine.step(led, s, p, T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True)
    t = engine.step(led, s, p, T0 + timedelta(minutes=5), mk([c(1, 100, 100, 70, 72)], 72), 0.0, False)
    assert t and t[0]["side"] == "cover" and t[0]["reason"] == "target" and t[0]["pnl"] > 0


def test_borrowed_ideas_are_labelled_and_stay_under_a_quarter_of_the_lab():
    act = active()
    grok = [s for s in act if s.get("origin") == "grok"]
    assert grok and all(s["id"].startswith("G") for s in grok)
    assert len(grok) <= len(act) // 4
    assert params_for(grok[0], P)["take_profit_r"] == 2.5
