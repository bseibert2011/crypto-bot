from datetime import datetime, timedelta, timezone

from bot.lab import engine, manage, sessions
from tests.test_core import P

T = datetime(2026, 12, 8, 14, 0, tzinfo=timezone.utc)      # 9 AM Eastern: US morning


def test_sessions_cover_the_whole_day():
    assert [sessions.session_of(T.replace(hour=h)) for h in (0, 6, 7, 12, 13, 16, 17, 20, 21, 23)] == \
        ["asia", "asia", "london", "london", "us_am", "us_am", "us_pm", "us_pm", "late", "late"]
    assert sessions.hours_ok(T, ["us_am"]) and not sessions.hours_ok(T, ["asia", "london"]) and sessions.hours_ok(T, None)


def _mkt(base=None):
    return {"DOGE/USD": {"bid": 1.0, "ask": 1.001, "atr": 0.02, "trend": True, "frac": 1.0,
                         "b15": [{"t": engine.iso(T), "o": 1, "h": 1, "l": 1, "c": 1, "v": 1}], "base": base or []}}


V = {"id": "X", "family": "random", "check_every": 5, "set": {}}


def test_outside_its_hours_a_strategy_buys_nothing_but_still_sells():
    p = {**P, "rand_pct": 1.0, "hours": ["asia"]}
    led = engine.fresh_book(P)
    assert engine.step(led, V, p, T, _mkt(), 0.0, True) == []                                    # 9 AM ET: not Asia
    assert engine.step(led, V, p, T.replace(hour=2), _mkt(), 0.0, True)[0]["side"] == "buy"      # Asia: buys
    stop = led.positions["DOGE/USD"]["stop"]
    bar = {"t": engine.iso(T + timedelta(minutes=5)), "o": 1, "h": 1, "l": stop * 0.99, "c": stop * 0.99, "v": 1}
    t = engine.step(led, V, p, T + timedelta(minutes=10), _mkt([bar]), 0.0, False)
    assert t and t[0]["side"] == "sell"                                                          # exits run any time


def sell(entry_hour, day, pnl, held=1.0):
    opened = datetime(2026, 9, 1, entry_hour, 0, tzinfo=timezone.utc) + timedelta(days=day)
    return {"side": "sell", "ts": (opened + timedelta(hours=held)).isoformat(), "pnl": pnl, "held_hours": held}


CUT = datetime(2026, 9, 1, tzinfo=timezone.utc) + timedelta(days=60)


def test_report_splits_by_session_and_learn_check_days():
    tr = [sell(14, d, 5.0) for d in range(10)] + [sell(3, d, -4.0) for d in range(10)] + [sell(14, 70, 2.0), sell(3, 70, -1.0)]
    r = sessions.report(tr, CUT)
    assert r["us_am"]["learn"] == {"n": 10, "wins": 10, "pnl": 50.0, "win_pct": 100.0}
    assert r["asia"]["learn"]["pnl"] == -40.0 and r["asia"]["check"]["n"] == 1
    assert sessions.pick_hours(r) == ["us_am"]
    assert sessions.check_pnl(tr, CUT) == 1.0 and sessions.check_pnl(tr, CUT, ["us_am"]) == 2.0


def test_no_hours_picked_when_every_session_makes_money_or_too_few_trades():
    assert sessions.pick_hours(sessions.report([sell(14, d, 5.0) for d in range(10)] + [sell(3, d, 1.0) for d in range(10)], CUT)) is None
    assert sessions.pick_hours(sessions.report([sell(14, d, 5.0) for d in range(3)] + [sell(3, d, -1.0) for d in range(10)], CUT)) is None


def test_daily_job_builds_hours_versions_of_its_best_strategies():
    tr = [sell(14, d, 5.0) for d in range(30)] + [sell(3, d, -4.0) for d in range(30)]
    act = [{"id": "B", "name": "Best", "family": "breakout", "check_every": 5, "set": {"vol_mult": 2.5}}]
    past = {"B": {"return_pct": 3.0, "closed": 60}}
    out = manage.learned_hours(act, past, {"B": sessions.report(tr, CUT)}, "2026-12-08", set())
    assert out[0]["set"] == {"vol_mult": 2.5, "hours": ["us_am"]} and out[0]["id"] == "H120801"
    assert out[0]["name"] == "Best · US morning only" and "last 30 days" in out[0]["about"]
    assert manage.learned_hours([{**act[0], "set": {"hours": ["us_am"]}}], past, {"B": sessions.report(tr, CUT)}, "2026-12-08", set()) == []


def test_some_new_ideas_try_trading_hours():
    c = manage.make_candidates("2026-12-11", set(), n=200)
    with_hours = [x for x in c if x["set"].get("hours")]
    assert 10 < len(with_hours) < 60 and all(set(x["set"]["hours"]) <= set(sessions.NAMES) for x in with_hours)
