from bot.lab import pipeline as PL
from bot.lab.manage import fingerprint
from bot.lab.variants import EXTRA_SETTINGS
from tests.test_core import P


def _r(ret=-5.0, n=40, pf=0.8, g=None, h1=None, h2=None):
    r = {"return_pct": ret, "closed": n, "profit_factor": pf, "first_half_pct": ret if h1 is None else h1,
         "second_half_pct": ret if h2 is None else h2}
    if g is not None:
        r["entry_exit"] = {"gross": {"24h": {"all": g}}, "entries": 40}
    return r


BASE = {"id": "S1", "name": "Bounce after a drop · 15m", "family": "drop_bounce", "check_every": 15,
        "set": {"drop_pct": 0.05, "stop_atr": 2.0, "stop_max": 0.08}, "status": "retired", "about": "buys bounces"}


def test_diagnosis():
    assert PL.diagnose(_r(g=-0.8), 0.0) == "wrong side"
    assert PL.diagnose(_r(g=0.9), 0.0) == "exits or costs"
    assert PL.diagnose(_r(g=0.1), 0.0) == "no edge"
    assert PL.diagnose({}, 0.0) == "unknown"


def test_quick_test_needs_trades_profit_factor_and_both_halves():
    assert PL.quick_pass(_r(ret=8, pf=1.3, h1=3, h2=4))
    assert not PL.quick_pass(_r(ret=8, pf=1.3, h1=-1, h2=9))
    assert not PL.quick_pass(_r(ret=8, n=10, pf=1.3, h1=3, h2=4))


def test_failed_idea_gets_fixes_that_fit_its_diagnosis():
    st = {"ideas": {}}
    assert PL.enter(st, BASE, _r(g=-0.9), 0.0, "2026-12-10", "retired")
    assert not PL.enter(st, BASE, _r(g=-0.9), 0.0, "2026-12-10", "retired")      # once
    fixes = PL.queue(st, "2026-12-11", {"S1"}, [], set(), fingerprint)
    assert len(fixes) == PL.PER_ROUND and fixes[0]["set"]["side"] == "short"      # wrong side: bet the other way first
    for f in fixes:
        assert f["origin"] == "review" and f["root"] == "S1" and f["round"] == 1 and f["status"] == "candidate"
        assert set(f["set"]) <= set(P) | EXTRA_SETTINGS and f["id"].startswith("RV261211")
    assert BASE["set"] == {"drop_pct": 0.05, "stop_atr": 2.0, "stop_max": 0.08}     # the original is untouched
    assert PL.queue(st, "2026-12-11", set(), [], set(), fingerprint) == []          # round still waiting for results


def test_rescuer_suggestions_go_first():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    sugg = [{"id": "x1", "root": "S1", "what": "only after a 3-day fall", "set": {"drop_pct": 0.08}}]
    fixes = PL.queue(st, "2026-12-11", set(), sugg, set(), fingerprint)
    assert "only after a 3-day fall" in fixes[0]["name"] and fixes[0]["set"]["drop_pct"] == 0.08
    assert st["used_suggestions"] == ["x1"]


def test_a_fix_that_passes_is_promoted():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    fixes = PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)
    past = {f["id"]: _r(g=0.9) for f in fixes}
    past[fixes[1]["id"]] = _r(ret=12, pf=1.4, h1=5, h2=6, g=1.2)
    got = PL.update(st, past, 0.0, "2026-12-11")
    assert got == [("S1", fixes[1]["id"])] and st["ideas"]["S1"]["status"] == "promoted"


def test_enough_is_enough_after_three_rounds():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    for day in ("2026-12-11", "2026-12-12", "2026-12-13"):
        fixes = PL.queue(st, day, set(), [], set(), fingerprint)
        assert fixes and st["ideas"]["S1"]["status"] == "reviewing"
        PL.update(st, {f["id"]: _r(g=0.9) for f in fixes}, 0.0, day)
    i = st["ideas"]["S1"]
    assert i["status"] == "shelved" and "none passed" in i["verdict"] and len(i["fixes"]) > 2 * PL.PER_ROUND
    assert any(" + " in f["what"] for f in i["fixes"] if f["round"] == 3)       # round 3 combines the closest fixes


def test_shelved_at_once_when_nothing_has_any_direction():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.05), 0.0, "2026-12-10", "retired")
    fixes = PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)
    PL.update(st, {f["id"]: _r(g=0.02) for f in fixes}, 0.0, "2026-12-11")
    assert st["ideas"]["S1"]["status"] == "shelved" and "no direction" in st["ideas"]["S1"]["verdict"]


def test_rescuer_can_reopen_a_shelved_idea_once():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.05), 0.0, "2026-12-10", "retired")
    PL.update(st, {f["id"]: _r(g=0.02) for f in PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)}, 0.0, "2026-12-11")
    sugg = [{"id": "y1", "root": "S1", "what": "use the daily chart's trend", "set": {"chart": 240}}]
    PL.reopen(st, sugg, "2026-12-12")
    assert st["ideas"]["S1"]["status"] == "reviewing" and st["ideas"]["S1"]["reopened"] == 1
    fx = PL.queue(st, "2026-12-12", set(), sugg, set(), fingerprint)
    assert "daily chart" in fx[0]["name"]


def test_untested_fixes_dont_block_an_idea():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)
    PL.update(st, {}, 0.0, "2026-12-12")
    assert all(f["result"].startswith("not tested") for f in st["ideas"]["S1"]["fixes"])
    assert PL.queue(st, "2026-12-12", set(), [], set(), fingerprint)


def test_readme(tmp_path):
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    PL.write(st, tmp_path)
    assert "Being reviewed" in (tmp_path / "README.md").read_text() and (tmp_path / "ideas.json").exists()


def test_daily_job_sends_failures_into_review_and_lets_passing_fixes_join():
    from bot.lab import manage
    today = "2026-12-11"
    retired = {**BASE, "id": "S9", "status": "retired", "retired_at": today, "reason": "lost"}
    near = {**BASE, "id": "S120901", "status": "candidate", "origin": "search"}
    doc = {"strategies": [{"id": "A", "name": "A", "family": "breakout", "status": "active", "set": {}}, retired]}
    pipe = {"ideas": {}}
    PL.enter(pipe, {**BASE, "id": "S5"}, _r(g=0.9), 0.0, "2026-12-10", "retired")
    fixes = PL.queue(pipe, today, set(), [], set(), fingerprint)
    past = {"Y": {"entry_exit": {"gross": {"24h": {"all": 0.0}}}}, "Z": {"entry_exit": {"gross": {"24h": {"all": 0.0}}}},
            "S9": _r(g=-0.9), "S120901": _r(g=1.1, n=30), **{f["id"]: _r(g=0.9) for f in fixes}}
    past[fixes[0]["id"]] = _r(ret=12, pf=1.4, h1=5, h2=6, g=1.2)
    ch = manage.review_ideas(pipe, doc, [near] + fixes, past, None, today)
    joined = [s for s in doc["strategies"] if s["id"] == fixes[0]["id"]]
    assert joined and joined[0]["status"] == "active" and joined[0]["long_check"] and joined[0]["parent"] == "S5"
    assert any(c["action"] == "added" and "pipeline" in c["by"] for c in ch)
    assert pipe["ideas"]["S9"]["why"] == "wrong side" and pipe["ideas"]["S120901"]["why"] == "exits or costs"
