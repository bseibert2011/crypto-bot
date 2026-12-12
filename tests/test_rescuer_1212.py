"""Idea rescuer, 2026-12-12: the idea pipeline's test order, restored and placebo ideas, and a random control for
market-gated fixes that pass by sitting out half of the 90 days."""
import copy

from bot.lab import pipeline as PL
from bot.lab.manage import fingerprint
from tests.test_pipeline import BASE, _r


json_copy = copy.deepcopy


def _trades(rows, side="buy"):
    """Engine-style trade rows: [(entry day 'YYYY-MM-DD', result %)] -> open/close pairs."""
    out = []
    for i, (day, pct) in enumerate(rows):
        sym = f"C{i}/USD"
        out.append({"ts": f"{day}T12:00:00+00:00", "symbol": sym, "side": side, "dollars": 100.0})
        out.append({"ts": f"{day}T18:00:00+00:00", "symbol": sym, "side": "cover" if side == "short" else "sell",
                    "pnl": pct, "pnl_pct": pct / 100})
    return out


# ---------- test order: rescuer fixes first, then the longest wait

def test_rescuer_fixes_and_old_ideas_are_not_starved_by_new_ones(monkeypatch):
    monkeypatch.setattr(PL, "MAX_FIXES_PER_DAY", PL.PER_ROUND)
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    PL.update(st, {f["id"]: _r(g=0.9) for f in PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)}, 0.0,
              "2026-12-11")
    PL.enter(st, {**BASE, "id": "S7"}, _r(g=0.9), 0.0, "2026-12-12", "retired")      # fewer rounds
    st["ideas"]["S7"]["entered"] = "2026-12-09"                     # and waiting longer: it would go first otherwise
    assert {f["root"] for f in PL.queue(json_copy(st), "2026-12-13", set(), [], set(), fingerprint)} == {"S7"}
    sugg = [{"id": "R1", "root": "S1", "what": "only the biggest coins", "set": {"coins": ["BTC/USD"]}}]
    got = PL.queue(st, "2026-12-13", set(), sugg, set(), fingerprint)
    assert got[0]["root"] == "S1" and got[0]["set"]["coins"] == ["BTC/USD"] and st["used_suggestions"] == ["R1"]
    assert [f["root"] for f in got[1:]] == ["S7"] * (PL.PER_ROUND - 1)   # S1's menu fixes wait for a later round


def test_the_idea_that_waited_longest_goes_first(monkeypatch):
    monkeypatch.setattr(PL, "MAX_FIXES_PER_DAY", PL.PER_ROUND)
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    PL.update(st, {f["id"]: _r(g=0.9) for f in PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)}, 0.0,
              "2026-12-11")
    for i, day in enumerate(("2026-12-12", "2026-12-13")):                   # new ideas arrive every day
        PL.enter(st, {**BASE, "id": f"N{i}"}, _r(g=0.9), 0.0, day, "retired")
    got = PL.queue(st, "2026-12-14", set(), [], set(), fingerprint)
    assert {f["root"] for f in got} == {"S1"}                                 # last tested Dec 11: waited longest
    got = PL.queue(st, "2026-12-14", set(), [], set(), fingerprint)          # (S1 now waits for its results)
    assert {f["root"] for f in got} == {"N0"}


# ---------- restored and placebo ideas take no slots

def test_an_idea_back_in_the_lab_waits_while_it_trades():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-12", "retired")
    assert PL.queue(st, "2026-12-13", set(), [], set(), fingerprint, active={"S1"}) == []
    assert st["ideas"]["S1"]["status"] == "reviewing" and st["ideas"]["S1"]["verdict"].startswith("back in the lab")
    got = PL.queue(st, "2026-12-14", set(), [], set(), fingerprint, active=set())  # retired again: review resumes
    assert got and "verdict" not in st["ideas"]["S1"]


def test_placebo_controls_are_not_rescued():
    pl = {**BASE, "id": "UC6", "name": "Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise"}
    st = {"ideas": {}}
    assert not PL.enter(st, pl, _r(g=0.9), 0.0, "2026-12-12", "retired") and "UC6" not in st["ideas"]
    st["ideas"]["UC6"] = {"name": pl["name"], "base": pl, "status": "reviewing", "round": 1, "fixes": [],
                          "why": "exits or costs", "entered": "2026-12-12"}             # entered before this rule
    assert PL.queue(st, "2026-12-13", set(), [], set(), fingerprint) == []
    assert st["ideas"]["UC6"]["status"] == "shelved" and "placebo" in st["ideas"]["UC6"]["verdict"]


# ---------- a gated pass must beat random entries of its side on the same days

def test_same_days_edge_compares_with_random_entries_of_those_days():
    mine = _trades([("2026-11-20", 2.0), ("2026-11-21", 1.0)], "short")
    rand = _trades([("2026-11-20", 1.0)] * 6 + [("2026-11-22", 2.0)] * 6 + [("2026-10-01", -5.0)] * 6, "short")
    assert abs(PL.same_days_edge(mine, rand) - 0.0) < 1e-9          # 1.5 vs 1.5 (Oct 1 is far from its days)
    assert PL.same_days_edge(mine, rand[:4]) is None                  # too few random trades to judge


def _gated_state():
    st = {"ideas": {}}
    PL.enter(st, {**BASE, "set": {**BASE["set"], "side": "short"}}, _r(g=0.9), 0.0, "2026-12-10", "retired")
    fixes = PL.queue(st, "2026-12-11", set(), [{"id": "g1", "root": "S1", "what": "only in a downtrend",
                                                 "set": {"when": [["btc_regime", -1e18, -0.03]]}}], set(), fingerprint)
    sat = {**_r(ret=12, n=30, pf=1.4, h1=0.0, h2=12, g=1.0), "first_half_closed": 0, "second_half_closed": 30}
    past = {f["id"]: _r(g=0.9) for f in fixes}
    past[fixes[0]["id"]] = sat
    return st, fixes[0]["id"], past


def test_a_gated_fix_no_better_than_random_shorts_the_same_days_fails():
    st, fid, past = _gated_state()
    days = [f"2026-11-{d:02d}" for d in range(10, 25)]
    trades = {fid: _trades([(d, 0.8) for d in days] * 2, "short"), "SR": _trades([(d, 0.7) for d in days], "short"),
              "Y": _trades([(d, -3.0) for d in days])}                     # longs lost: the wrong control to use
    assert PL.update(st, past, 0.0, "2026-12-11", trades) == []
    res = st["ideas"]["S1"]["fixes"][0]["result"]
    assert not res["passed"] and abs(res["vs_random_same_days"] - 0.1) < 1e-6


def test_a_gated_fix_that_beats_random_the_same_days_passes():
    st, fid, past = _gated_state()
    days = [f"2026-11-{d:02d}" for d in range(10, 25)]
    trades = {fid: _trades([(d, 2.0) for d in days] * 2, "short"), "SR": _trades([(d, 0.7) for d in days], "short")}
    assert PL.update(st, past, 0.0, "2026-12-11", trades) == [("S1", fid)]
    assert st["ideas"]["S1"]["fixes"][0]["result"]["vs_random_same_days"] > PL.GATE_EDGE


def test_without_trades_or_with_both_halves_profitable_the_rule_is_as_before():
    st, fid, past = _gated_state()
    assert PL.update(st, past, 0.0, "2026-12-11") == [("S1", fid)]          # no trades given: as before
    st, fid, past = _gated_state()
    past[fid] = {**past[fid], "first_half_pct": 2.0, "first_half_closed": 8}   # made money in both halves
    days = [f"2026-11-{d:02d}" for d in range(10, 25)]
    trades = {fid: _trades([(d, 0.8) for d in days], "short"), "SR": _trades([(d, 0.7) for d in days], "short")}
    assert PL.update(st, past, 0.0, "2026-12-11", trades) == [("S1", fid)]
