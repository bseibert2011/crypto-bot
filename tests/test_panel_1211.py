"""Idea panel 2026-12-11: random twins at the rate the engine really looks (G4/G3), no judging on the data a strategy
was picked on (G1), best period removed (G2), finalists kept (G6), live-only grace (G8)."""
from datetime import datetime, timedelta, timezone

from bot.lab import deepcheck, longcheck, manage

T0 = datetime(2025, 1, 1, tzinfo=timezone.utc)


def _bars(days, coins):
    t = [(T0 + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ") for i in range(days * 96)]
    return {c: [{"t": x} for x in t] for c in coins}


# ---------- G4/G3: twins look as the engine steps
def test_twin_looks_count_15_minute_steps_and_only_listed_coins():
    bars = _bars(10, ["BTC/USD", "ETH/USD", "UNI/USD"])               # UNI has no Coinbase perpetual (conftest list)
    days = longcheck.coin_days(bars, T0, T0 + timedelta(days=10))
    s5 = {"id": "M", "name": "m", "family": "momentum", "check_every": 5, "set": {}}
    assert longcheck.twin_looks(s5, days) == 10 * 96 * 2               # 5-minute strategy: still 96 looks a day
    assert longcheck.twin_looks({**s5, "set": {"coins": ["BTC/USD", "UNI/USD"]}}, days) == 10 * 96
    tw = longcheck.twins(s5, 96, looks=longcheck.twin_looks(s5, days))[0]
    assert abs(tw["set"]["rand_pct"] - 96 / (10 * 96 * 2)) < 1e-12


def test_twin_looks_only_count_days_in_the_strategys_market_states():
    bars = _bars(10, ["BTC/USD"])
    days = longcheck.coin_days(bars, T0, T0 + timedelta(days=10))
    states = {(T0 + timedelta(days=k)).strftime("%Y-%m-%d"): "bull" if k < 4 else "bear" for k in range(10)}
    s = {"id": "MS", "family": "momentum", "check_every": 5, "set": {"states": ["bull"]}}
    assert longcheck.twin_looks(s, days, states) == 4 * 96
    assert longcheck.twin_looks({**s, "set": {"states": ["bull"], "hours": ["us_am"]}}, days, states) == 4 * 96 * 4 / 24


def test_periods_with_too_few_random_trades_are_not_judged():
    own, rnd = [1.0, 1.2, 0.9, 1.1], [0.1, 2.0, 0.2, 0.3]           # random only "wins" in a period with 5 trades
    assert "better in 3 of 4 periods)" in longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [40, 40, 40, 40])
    v = longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [40, 5, 40, 40])
    assert "the entry adds" in v and "3 of 3" in v and "not judged" in v
    assert longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [40, 5, 3, 2]).startswith("beats random entries")
    assert longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [5, 5, 3, 2]) == "not enough trades to compare"
    assert "the entry adds" in longcheck.edge_verdict(1.0, 0.2, own, [0.1, 0.2, 0.2, 0.3], [])   # old callers unchanged


def test_deep_check_years_with_too_few_random_trades_are_not_judged():
    y = lambda ret, own, rand, rn: {"ret": ret, "n": 30, "own": own, "rand": rand, "rand_n": rn, "btc": 10.0}
    yrs = [y(5, 1.0, 2.0, 4), y(4, 1.0, 0.1, 40), y(3, 1.0, 0.2, 40), y(2, 1.0, 0.3, 40)]
    assert deepcheck.verdict(yrs).startswith("lasts") and "of 3 years" in deepcheck.verdict(yrs)
    assert not deepcheck.verdict([{**x, "rand_n": 3} for x in yrs]).startswith("lasts")      # nothing to compare


# ---------- G1: chosen_on
CHOSEN = {"by": "deepcheck", "from": "2020-01-10", "to": "2026-12-10"}


def test_years_inside_chosen_on_are_left_out_of_the_deep_check_verdict():
    yrs = [{"year": 2020 + k, "ret": 5, "n": 30, "own": 1.0, "rand": 0.0, "rand_n": 40, "btc": 10.0} for k in range(7)]
    v = deepcheck.verdict(yrs, CHOSEN)
    assert v.startswith("in-sample: forward test only") and all(y["in_sample"] for y in yrs)
    fresh = [dict(y) for y in yrs]
    assert deepcheck.verdict(fresh, {"by": "90d", "from": "2023-01-01", "to": "2026-12-10"}).startswith("lasts: made money in 3 of 3")
    assert [y["in_sample"] for y in fresh] == [False, False, False, True, True, True, True]


def test_periods_inside_chosen_on_are_left_out_of_the_2_year_rule():
    per = [{"from": f"2025-0{1 + 2 * k}-01T00:00:00Z", "to": f"2025-0{3 + 2 * k}-01T00:00:00Z", "return_pct": 5.0,
            "n": 30, "overlaps_90d": k == 3} for k in range(4)]
    h = longcheck.holds([dict(c) for c in per], 1.5, 120, CHOSEN)
    assert not h["holds_up"] and h["status"] == "in-sample: forward test only" and h["in_sample_periods"] == 4
    h = longcheck.holds([dict(c) for c in per], 1.5, 120, {"by": "90d", "from": "2025-05-15", "to": "2025-12-10"})
    assert h["in_sample_periods"] == 2 and h["holds_up"]


def test_variants_and_rescues_keep_chosen_on(tmp_path, monkeypatch):
    s = {"id": "MS1", "name": "m", "family": "momentum", "check_every": 5, "set": {}, "chosen_on": CHOSEN}
    assert all(v["chosen_on"] == CHOSEN for v in longcheck.chart_versions([s]) + longcheck.slow_exit_versions([s], {
        "position_pct": 0.2, "max_positions": 2}))
    import json
    (tmp_path / "lab" / "longcheck").mkdir(parents=True)
    (tmp_path / "lab" / "longcheck" / "rescued.json").write_text(json.dumps([{**s, "id": "MS1~exit", "parent": "MS1",
                                                                             "fix": "exit", "set": {"take_profit_r": 2}}]))
    monkeypatch.setattr(manage, "ROOT", tmp_path)
    assert manage.rescued_from_longcheck({"strategies": []}, "2026-12-11", set())[0]["chosen_on"] == CHOSEN


# ---------- G2: best period removed
def test_one_great_period_cannot_carry_a_strategy():
    mk = lambda *r: [{"return_pct": x, "n": 40, "overlaps_90d": i == 3} for i, x in enumerate(r)]
    h = longcheck.holds(mk(-14.32, 149.27, 0.92, 8.81), 2.35, 166)          # BE1@4h, 2-year check of 2026-12-11
    assert not h["holds_up"] and h["status"] == "loses without its best period" and h["best_removed_avg_pct"] == -6.7
    assert longcheck.holds(mk(9.77, 11.79, 7.79, 20.52), 1.69, 217)["holds_up"]          # RS121004: +8.8%
    one = [{"return_pct": 30.0, "n": 40, "overlaps_90d": False}, {"return_pct": 0.0, "n": 0, "overlaps_90d": False},
           {"return_pct": 4.0, "n": 40, "overlaps_90d": True}, {"return_pct": 3.0, "n": 40, "overlaps_90d": True}]
    assert longcheck.without_best(one) == 3.5                     # 1 unseen period: all periods traded, best removed


# ---------- G6 / G8
def test_last_runs_finalists_stay_in_the_check():
    prev = {"results": [{"id": "BE1@4h", "holds_up": True}, {"id": "F", "holds_up": False}],
            "rescue": [{"id": "X@1h~exit", "parent": "X@1h", "rescued": True}],
            "edge_check": [{"id": "G5@4h", "verdict": "the entry adds +3.0% a trade"}]}
    assert longcheck.kept_from(prev) == ["BE1", "X", "G5"]
    s = lambda i: {"id": i, "name": i, "family": "breakout", "check_every": 15, "set": {"k": i}, "status": "active"}
    doc = {"strategies": [s("A"), s("BE1"), s("P")]}
    picked, _ = longcheck.pick(doc, [{"id": "P", "return_pct": 9, "closed": 40}], 1, keep=["BE1", "gone"])
    assert [x["id"] for x in picked] == ["A", "BE1", "P"]


def test_live_only_strategies_get_14_days_before_making_room():
    st = lambda i, fam, added, ce=15: {"id": i, "name": i, "family": fam, "check_every": ce, "added": added,
                                       "status": "active", "set": {}}
    ss = [st("SM1", "smart_money", "2026-12-01"), st("SM2", "smart_money", "2026-12-05"), st("W", "breakout", "2026-12-01")]
    past = {"W": {"return_pct": 5.0}}
    assert manage.weakest(ss, {}, past, "2026-12-11")["id"] == "W"           # SM1/SM2 protected (0 < 5 otherwise)
    assert manage.weakest(ss, {}, past, "2026-12-16")["id"] == "SM1"          # 15 days: no longer protected
    many = [st(f"SM{k}", "smart_money", f"2026-12-0{k}") for k in range(1, 7)] + [ss[2]]
    assert manage.protected(many, "2026-12-11") == {"SM6", "SM5", "SM4", "SM3"}
