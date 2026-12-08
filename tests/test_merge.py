from bot.lab import merge


def s(i, status="active", **set_):
    return {"id": i, "family": "breakout", "check_every": 15, "set": set_, "status": status}


def test_daily_decisions_are_reapplied_on_top_of_newer_files():
    before = [s("A"), s("Q", vol_mult=2.0)]
    after = [s("A"), {**s("Q", vol_mult=2.0), "status": "retired", "retired_at": "d", "reason": "weak"}, s("N1", vol_mult=3.0)]
    changes = [{"id": "Q", "action": "retired"}, {"id": "N1", "action": "added"}]
    pending = merge.diff(before, after, changes)
    assert [x["id"] for x in pending["add"]] == ["N1"] and pending["retire"][0]["id"] == "Q"
    newest = {"strategies": [s("A"), s("Q", vol_mult=2.0), s("G9", vol_mult=9.0)]}          # someone added G9 meanwhile
    doc, log, done = merge.apply(pending, newest, [{"id": "G9"}], max_active=10)
    ids = {x["id"]: x["status"] for x in doc["strategies"]}
    assert ids == {"A": "active", "Q": "retired", "G9": "active", "N1": "active"} and done == ["N1", "Q"]
    assert [c["id"] for c in log] == ["G9", "Q", "N1"]


def test_no_duplicates_and_the_cap_holds():
    pending = {"add": [s("N1", vol_mult=3.0), s("N2", vol_mult=4.0)], "retire": [], "changes": []}
    doc = {"strategies": [s("A"), s("X", vol_mult=3.0)]}                                     # same as N1
    doc, _, done = merge.apply(pending, doc, [], max_active=3)
    assert done == ["N2"]
    doc, _, done = merge.apply({"add": [s("N3", vol_mult=5.0)], "retire": [], "changes": []}, doc, [], max_active=3)
    assert done == []
