from datetime import datetime, timedelta, timezone

from bot.lab import engine, exitlab, manage, moves
from tests.test_core import P
from tests.test_shorts import SP, T0, c, mk


def test_flip_shorts_at_a_buy_signal():
    s = {"id": "F", "family": "random", "check_every": 5, "set": {}}
    led = engine.fresh_book(P)
    t = engine.step(led, s, {**SP, "rand_pct": 1.0, "side": "short", "flip": False}, T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True)
    assert t[0]["side"] == "short"
    led = engine.fresh_book(P)
    t = engine.step(led, s, {**P, "rand_pct": 1.0, "flip": True, "side": "short"}, T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True)
    assert t[0]["side"] == "short"                      # a short position opened from the (unmirrored) buy signal


def test_when_gate_and_entry_features_are_recorded(monkeypatch):
    monkeypatch.setattr(engine, "moves_features", lambda *a: {"mom_4h": 0.05, "hour": 3.0})
    s = {"id": "W", "family": "random", "check_every": 5, "set": {}}
    led = engine.fresh_book(P)
    p = {**P, "rand_pct": 1.0, "when": [["mom_4h", 0.1, 1e18]]}
    assert engine.step(led, s, p, T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True) == []
    t = engine.step(led, s, {**p, "when": [["mom_4h", 0.01, 1e18]]}, T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True)
    assert t and t[0]["f"] == {"mom_4h": 0.05, "hour": 3.0}


def test_flip_only_for_strategies_that_pick_the_wrong_side():
    ee = lambda g: {"learn_n": 40, "check_n": 20, "gross": {"24h": {"learn": g, "check": g, "all": g}}}
    past = {"Y": {"entry_exit": ee(-0.1)}, "Z": {"entry_exit": ee(-0.1)}, "BAD": {"entry_exit": ee(-1.2)},
            "COSTLY": {"entry_exit": ee(-0.15)}}
    act = [{"id": i, "name": i, "family": "breakout", "check_every": 15, "set": {}} for i in ("BAD", "COSTLY")]
    out = manage.learned_flips(act, past, "2026-12-08", set())
    assert [o["parent"] for o in out] == ["BAD"] and out[0]["set"]["flip"] is True


def test_deploy_map_keeps_a_condition_only_if_it_wins_on_unseen_days():
    cut = datetime(2026, 11, 1, tzinfo=timezone.utc)
    tr = []
    for i in range(40):
        good = i % 2 == 0
        ts = (cut - timedelta(days=40 - i)).isoformat() if i < 30 else (cut + timedelta(days=i - 29)).isoformat()
        tr += [{"side": "buy", "symbol": f"S{i}", "ts": ts, "f": {"ma50": 0.1 if good else -0.1}},
               {"side": "sell", "symbol": f"S{i}", "ts": ts, "pnl": 5.0 if good else -6.0}]
    s = {"id": "Q", "name": "Q", "family": "breakout", "check_every": 15, "set": {}}
    out = manage.learned_deploy([s], {}, {"Q": tr}, cut, "2026-12-08", set())
    assert len(out) == 1 and out[0]["set"]["when"][0][0] == "ma50" and out[0]["set"]["when"][0][1] > -0.1


def test_gross_moves_and_big_swing_study_settings():
    bars = [{"t": (T0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": 100, "h": 101, "l": 99, "c": 100 + i * 0.01}
            for i in range(400)]
    j = exitlab.judge({"ts": T0.isoformat(), "side": "buy", "price": 100.0, "stop": 95.0}, bars, cost=0.0)
    assert j["move_4h"] > 0 and j["move_24h"] > j["move_4h"]
    assert moves._within(1440) == "24 hours" and moves._within(60) == "60 minutes"


def test_retirement_says_why(tmp_path, monkeypatch):
    menu = {n: {"learn": 0.1, "check": -0.4, "all": 0} for n, _ in exitlab.MENU}
    menu["target 2R"] = {"learn": 0.6, "check": 0.5, "all": 0.5}
    ee = lambda g, up: {"entries": 50, "up_first_pct": up, "gross": {"24h": {"all": g}}, "menu": menu,
                        "best_learn": "target 2R", "actual": {"learn": -0.2, "check": -0.3}}
    past = {"Y": {"entry_exit": ee(0.0, 47)}, "Z": {"entry_exit": ee(0.0, 49)}, "Q": {"entry_exit": ee(0.9, 55)}}
    txt = manage.autopsy(past["Q"], past)
    assert "right side" in txt and "55%" in txt and "target 2R" in txt


def test_rescued_strategies_join_the_lab(tmp_path, monkeypatch):
    import json
    (tmp_path / "lab" / "longcheck").mkdir(parents=True)
    (tmp_path / "lab" / "longcheck" / "rescued.json").write_text(json.dumps(
        [{"id": "TD2~market", "name": "TD2 · only in down markets", "family": "trend_daily", "check_every": 15,
          "set": {"side": "short", "regime": ["down"]}, "parent": "TD2", "fix": "only in down markets"}]))
    monkeypatch.setattr(manage, "ROOT", tmp_path)
    out = manage.rescued_from_longcheck({"strategies": []}, "2026-12-09", set())
    assert out[0]["origin"] == "rescue" and out[0]["status"] == "active" and out[0]["id"].startswith("RS")
