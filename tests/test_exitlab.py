from datetime import datetime, timedelta, timezone

import pytest

from bot.lab import exitlab, manage

T0 = datetime(2026, 12, 1, 12, 0, tzinfo=timezone.utc)


def b(i, o, h, l, c):
    return {"t": (T0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": h, "l": l, "c": c, "v": 1}


def buy(side="buy", price=100.0, stop=95.0):
    return {"ts": T0.isoformat(), "side": side, "price": price, "stop": stop, "symbol": "X/USD"}


def test_each_exit_is_replayed_on_the_same_path():
    path = [b(0, 100, 106, 99, 105), b(1, 105, 111, 104, 110), b(2, 110, 110, 90, 91)]   # +1R, +2R, then a crash
    j = exitlab.judge(buy(), path, 0.0)
    assert j["target 1R"] == pytest.approx(0.05)
    assert j["target 2R"] == pytest.approx(0.10)
    assert j["target 3R"] == pytest.approx(-0.05)           # never got there, stopped out in the crash
    assert j["up_first"] is True


def test_hold_sells_after_the_time_and_costs_count_twice():
    path = [b(i, 100, 101, 99.5, 100 + i * 0.1) for i in range(30)]   # 2.5 hours, drifting up
    j = exitlab.judge(buy(), path, 0.001)
    assert j["hold 1h"] == pytest.approx((100 + 11 * 0.1) / 100 - 1 - 0.002)


def test_shorts_are_judged_upside_down():
    path = [b(0, 100, 100.5, 94, 95), b(1, 95, 95.5, 89, 90)]
    j = exitlab.judge(buy("short", 100.0, 105.0), path, 0.0)
    assert j["up_first"] is True and j["target 1R"] > 0.04


def test_stop_comes_before_the_target_in_one_candle():
    j = exitlab.judge(buy(), [b(0, 100, 120, 90, 100)], 0.0)
    assert j["target 1R"] == pytest.approx(-0.05)


def test_summary_splits_learn_and_check_days_and_picks_the_best_learn_exit():
    cut = T0 + timedelta(days=1)
    rows = [{"t0": T0, "up_first": True, **{n: 0.01 for n, _ in exitlab.MENU}},
            {"t0": cut + timedelta(hours=1), "up_first": False, **{n: -0.01 for n, _ in exitlab.MENU}}]
    rows[0]["target 2R"] = 0.03
    s = exitlab.summarize(rows, [(T0, 0.0), (cut, -0.02)], cut)
    assert s["best_learn"] == "target 2R" and s["menu"]["target 2R"]["learn"] == 3.0 and s["menu"]["target 2R"]["check"] == -1.0
    assert s["up_first_pct"] == 50.0 and s["actual"] == {"learn": 0.0, "check": -2.0}


def test_daily_job_tries_an_exit_only_when_it_also_won_on_unseen_days():
    menu = {n: {"learn": 0.1, "check": 0.1, "all": 0.1} for n, _ in exitlab.MENU}
    menu["target 2R"] = {"learn": 0.8, "check": 0.6, "all": 0.7}
    ee = {"entries": 60, "learn_n": 40, "check_n": 20, "best_learn": "target 2R", "menu": menu,
          "actual": {"learn": 0.2, "check": 0.1}}
    s = {"id": "Q", "name": "Q strat", "family": "breakout", "check_every": 15, "set": {}}
    out = manage.menu_exits([s], {"Q": {"entry_exit": ee}}, "2026-12-08", set())
    assert len(out) == 1 and out[0]["set"]["take_profit_r"] == 2.0 and out[0]["set"]["trail_start_r"] == 99
    menu["target 2R"]["check"] = 0.05                                   # didn't hold up on the check days
    assert manage.menu_exits([s], {"Q": {"entry_exit": ee}}, "2026-12-08", set()) == []


def test_a_hair_of_difference_is_still_the_same_strategy():
    a = {"family": "early_signs", "check_every": 5, "set": {"conds": [["mom_4h", 0.011583624246271018, 1e18]]}}
    b = {"family": "early_signs", "check_every": 5, "set": {"conds": [["mom_4h", 0.01158301158301156, 1e18]]}}
    c = {"family": "early_signs", "check_every": 5, "set": {"conds": [["mom_4h", 0.0125, 1e18]]}}
    assert manage.fingerprint(a) == manage.fingerprint(b) != manage.fingerprint(c)
