"""An id tested earlier the same day is never given to a different rule later that day (Grok's audit, 2026-12-11)."""
import json

from bot.lab.manage import _new_id, ids_used_today


def test_ids_from_an_earlier_run_today_are_reserved(tmp_path):
    (tmp_path / "results.json").write_text(json.dumps(
        {"results": [], "ids_today": {"date": "2026-12-11", "ids": ["N121101", "N121102"]}}))
    used = ids_used_today(tmp_path, "2026-12-11")
    assert used == {"N121101", "N121102"}
    assert _new_id("N", "2026-12-11", used) == "N121103"


def test_yesterdays_ids_and_missing_files_reserve_nothing(tmp_path):
    assert ids_used_today(tmp_path, "2026-12-11") == set()                    # no results yet
    (tmp_path / "results.json").write_text(json.dumps({"results": []}))
    assert ids_used_today(tmp_path, "2026-12-11") == set()                    # older results without the list
    (tmp_path / "results.json").write_text(json.dumps({"ids_today": {"date": "2026-12-10", "ids": ["N121001"]}}))
    assert ids_used_today(tmp_path, "2026-12-11") == set()                    # a new day starts fresh
    (tmp_path / "results.json").write_text("not json")
    assert ids_used_today(tmp_path, "2026-12-11") == set()
