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
    j = exitlab.judge(buy(), path, cost=0.0)
    assert j["target 1R"] == pytest.approx(0.05)
    assert j["target 2R"] == pytest.approx(0.10)
    assert j["target 3R"] == pytest.approx(-0.05)           # never got there, stopped out in the crash
    assert j["up_first"] is True


def test_hold_sells_after_the_time_and_costs_count_twice():
    path = [b(i, 100, 101, 99.5, 100 + i * 0.1) for i in range(30)]   # 2.5 hours, drifting up
    j = exitlab.judge(buy(), path, cost=0.001)
    assert j["hold 1h"] == pytest.approx((100 + 11 * 0.1) / 100 - 1 - 0.002)


def test_shorts_are_judged_upside_down():
    path = [b(0, 100, 100.5, 94, 95), b(1, 95, 95.5, 89, 90)]
    j = exitlab.judge(buy("short", 100.0, 105.0), path, cost=0.0)
    assert j["up_first"] is True and j["target 1R"] > 0.04


def test_stop_comes_before_the_target_in_one_candle():
    j = exitlab.judge(buy(), [b(0, 100, 120, 90, 100)], cost=0.0)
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


def test_wider_stop_survives_a_shakeout_that_stops_the_normal_one():
    path = [b(0, 100, 100, 94, 96), b(1, 96, 111, 96, 110)]     # dips 6% (past a 5% stop) then runs
    j = exitlab.judge(buy(), path, cost=0.0)
    assert j["target 1R"] == pytest.approx(-0.05)
    assert j["target 1R, stop x1.5"] == pytest.approx(0.075)    # risk 7.5%, target +7.5%


def test_stop_width_turns_into_lab_settings():
    s = exitlab.settings_for("target 2R, stop x2", {"stop_atr": 2.0, "stop_max": 0.08})
    assert s["stop_atr"] == 4.0 and s["stop_max"] == 0.16 and s["take_profit_r"] == 2.0
    assert "stop_atr" not in exitlab.settings_for("target 2R", {"stop_atr": 2.0, "stop_max": 0.08})


def test_sweep_tries_neighbors_of_the_best_strategies_only():
    from tests.test_core import P
    s = {"id": "Q", "name": "Q", "family": "momentum", "check_every": 15, "set": {"mom_bars": 4, "mom_pct": 0.03, "mom_vol": 2.0}}
    weak = {"id": "W", "name": "W", "family": "momentum", "check_every": 15, "set": {}}
    past = {"Q": {"closed": 40, "profit_factor": 1.5, "return_pct": 12.0}, "W": {"closed": 40, "profit_factor": 0.8, "return_pct": -5.0}}
    kids = manage.sweep_neighbors([s, weak], past, P, "2026-12-08", set())
    assert kids and all(k["parent"] == "Q" and k["origin"] == "sweep" for k in kids)
    changed = [{k2: v for k2, v in k["set"].items() if s["set"].get(k2) != v} for k in kids]
    assert {"mom_bars": 3} in changed and {"mom_pct": 0.0399} in changed and all(len(c) <= 2 for c in changed)


def test_sweep_report_calls_a_lone_lucky_setting_not_robust():
    kids = [{"id": f"N{i}", "name": f"Q · sweep: x{i}"} for i in range(5)]
    past = {"Q": {"return_pct": 10.0}, **{f"N{i}": {"return_pct": r, "profit_factor": pf, "closed": 30}
                                          for i, (r, pf) in enumerate([(20, 1.5), (-3, 0.9), (-5, 0.8), (-1, 0.95), (2, 1.05)])}}
    rep = manage.sweep_report({"Q": kids}, past)
    assert rep[0]["robust"] is False and rep[0]["share_good"] == 40


def test_stop_widths_also_widen_a_familys_own_stop():
    from bot.lab.exitlab import MENU, settings_for
    name = next(n for n, _ in MENU if n.endswith("stop x2"))
    s = settings_for(name, {"stop_atr": 2.0, "stop_max": 0.08, "stop_min": 0.015, "stop_move_x": 1.5})
    assert s["stop_atr"] == 4.0 and s["stop_move_x"] == 3.0 and s["stop_min"] == 0.03 and s["stop_max"] == 0.16
