"""Idea panel 2026-12-12: finalists can't be retired to make room, one pipeline join per idea a day (B1); rescues
never judged on the period their fix was picked on, beats-random only on unseen periods, twins of gated strategies at
the real rate (B2); Bitcoin-hedged results for shorts (P12100102) and momentum longs (P12120101) (B3)."""
import json
from datetime import date, datetime, timedelta, timezone

from bot.lab import deepcheck, hedge, longcheck, manage, pipeline
from bot.lab.backtest import run_backtest
from tests.test_core import P

T0 = datetime(2025, 1, 1, tzinfo=timezone.utc)
TS = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")


def _st(i, added="2026-12-01", **kw):
    return {"id": i, "name": i, "family": "breakout", "check_every": 15, "added": added, "status": "active", "set": {}, **kw}


# ---------- B1: finalists stay
PREV = {"results": [{"id": "G5@4h", "holds_up": True}, {"id": "W120903@4h", "holds_up": True}, {"id": "F", "holds_up": False}],
        "rescue": [{"id": "W120903@1h~market", "parent": "W120903@1h", "rescued": True}],
        "edge_check": [{"id": "E1", "verdict": "the entry adds +1.0% a trade"}]}


def test_2_year_finalists_are_never_retired_to_make_room():
    keep = manage.finalists(PREV)
    assert keep == {"G5", "W120903", "E1"}
    ss = [_st("G5"), _st("W120903"), _st("E1"), _st("UC5"), _st("F")]
    past = {"G5": {"return_pct": -9.0}, "W120903": {"return_pct": -8.0}, "E1": {"return_pct": -7.0},
            "UC5": {"return_pct": -1.0}, "F": {"return_pct": 3.0}}
    assert manage.weakest(ss, {}, past, "2026-12-12")["id"] == "G5"                 # before: only the 90 days counted
    assert manage.weakest(ss, {}, past, "2026-12-12", keep)["id"] == "UC5"          # placebos are not protected
    assert manage.weakest(ss[:3], {}, past, "2026-12-12", keep) is None             # nothing left: the newcomer waits


def test_parents_of_active_chart_and_rescue_versions_stay():
    ss = [_st("BE1"), _st("UC4"), _st("X"), _st("D", deep_check=True),
          _st("RS121001", parent="BE1@4h", origin="rescue"), _st("RS121004", parent="UC4", origin="rescue"),
          _st("RV1", parent="X", origin="review")]                               # a pipeline fix doesn't protect its root
    assert manage.kept_versions_of(ss) == {"BE1", "UC4", "D"}
    past = {"BE1": {"return_pct": -9}, "UC4": {"return_pct": -8}, "D": {"return_pct": -8}, "X": {"return_pct": -1},
            "RS121001": {"return_pct": 5}, "RS121004": {"return_pct": 5}, "RV1": {"return_pct": 5}}
    assert manage.weakest(ss, {}, past, "2026-12-12")["id"] == "X"
    ss[4]["status"] = ss[5]["status"] = "retired"                                  # versions gone: parents can go
    assert manage.weakest(ss, {}, past, "2026-12-12")["id"] == "BE1"


def _full_lab(n=manage.MAX_ACTIVE):
    return {"strategies": [_st(f"S{k}") for k in range(n)]}


def test_add_rescued_says_who_the_room_is_for_and_waits_when_nothing_can_go():
    doc = _full_lab()
    past = {f"S{k}": {"return_pct": float(k)} for k in range(manage.MAX_ACTIVE)}
    ch = manage.add_rescued(doc, [_st("NEW", added="2026-12-12", about="x")], past, None, "2026-12-12",
                            manage.PIPELINE_ROOM)
    assert ch[0]["action"] == "retired" and ch[0]["id"] == "S0" and ch[0]["reason"] == manage.PIPELINE_ROOM
    assert doc["strategies"][0]["reason"] == manage.PIPELINE_ROOM
    doc = _full_lab()
    keep = {s["id"] for s in doc["strategies"]}
    assert manage.add_rescued(doc, [_st("NEW", about="x")], past, None, "2026-12-12", keep=keep) == []
    assert not any(s["id"] == "NEW" for s in doc["strategies"])


def test_at_most_one_pipeline_join_per_idea_a_day(monkeypatch):
    passed = [("MD1", "RV1"), ("MD1", "RV2"), ("MD1", "RV3"), ("BB", "RV4")]
    monkeypatch.setattr(pipeline, "update", lambda *a: list(passed))
    past = {"RV1": {"return_pct": 11.8, "closed": 42}, "RV2": {"return_pct": 38.8, "closed": 33},
            "RV3": {"return_pct": 25.3, "closed": 48}, "RV4": {"return_pct": 30.2, "closed": 30}}
    cands = [{**_st(i, added="2026-12-12"), "origin": "review", "status": "candidate", "about": ""} for i in past]
    doc = {"strategies": [_st("A")]}
    ch = manage.review_ideas({"ideas": {}}, doc, cands, past, None, "2026-12-12")
    assert sorted(c["id"] for c in ch if c["action"] == "added") == ["RV2", "RV4"]     # MD1's best fix only
    again = manage.review_ideas({"ideas": {}}, doc, cands, past, None, "2026-12-12")    # a second run the same day
    assert again == []


# ---------- B2: rescues judged only on what their fix wasn't picked on
def _periods():
    b = ["2024-12-11T19:15:00Z", "2025-06-12T07:00:00Z", "2025-06-12T07:15:00Z", "2025-12-11T19:00:00Z",
         "2025-12-11T19:15:00Z", "2026-06-12T07:00:00Z", "2026-06-12T07:15:00Z", "2026-12-11T19:00:00Z"]
    return [{"from": b[2 * k], "to": b[2 * k + 1], "n": 30, "return_pct": r, "overlaps_90d": k == 3}
            for k, r in enumerate((20.0, 4.0, 3.0, -30.0))]


def test_rescue_fix_is_picked_on_period_1_only_and_judged_on_periods_2_3():
    per = _periods()
    chosen = longcheck.widen(None, per[0]["from"], per[0]["to"], "2-year rescue fix")
    assert chosen == {"by": "2-year rescue fix", "from": per[0]["from"], "to": per[0]["to"]}
    h, ok = longcheck.rescue_verdict(per, 1.3, 120, chosen)
    assert [c["in_sample"] for c in per] == [True, False, False, False]            # period 2 starts after period 1 ends
    assert ok and h["in_sample_periods"] == 1
    per = _periods()
    per[2]["return_pct"] = -9.0                                                    # periods 2-3 lose on average
    assert not longcheck.rescue_verdict(per, 1.3, 120, chosen)[1]
    # a parent's own window is kept: the rescue's window covers both
    w = longcheck.widen({"by": "deepcheck", "from": "2020-01-10", "to": "2026-12-10"}, per[0]["from"], per[0]["to"], "fix")
    assert w["from"] == "2020-01-10" and w["to"] == "2026-12-10" and w["by"] == "deepcheck + fix"


def test_diagnose_picks_rescue_fixes_on_period_1_only():
    def tr(mood, pnl):
        return [{"side": "buy", "symbol": "X", "regime": mood}, {"side": "sell", "symbol": "X", "pnl": pnl}]
    up_wins = sum((tr("up", 50) + tr("down", -10) for _ in range(25)), [])
    flat = sum((tr("up", -5) + tr("down", -5) for _ in range(25)), [])
    res = [{"entry_exit": {}}] * 4
    _, fixes = longcheck.diagnose("X", res, [flat, up_wins, flat, flat], None, learn=longcheck.RESCUE_LEARN)
    assert not any(k == "market" for k, _, _ in fixes)                              # period 2's pattern is not used
    _, fixes = longcheck.diagnose("X", res, [up_wins, flat, flat, flat], None, learn=longcheck.RESCUE_LEARN)
    assert ("market", {"regime": ["up"]}, "only in up markets") in fixes


def test_rescued_strategies_carry_the_fix_window(tmp_path, monkeypatch):
    c = {"by": "2-year rescue fix", "from": "2024-12-11T19:15:00Z", "to": "2025-06-12T07:00:00Z"}
    (tmp_path / "lab" / "longcheck").mkdir(parents=True)
    (tmp_path / "lab" / "longcheck" / "rescued.json").write_text(json.dumps([
        {"id": "W~market", "name": "w · only in up markets", "family": "momentum", "check_every": 5, "set": {},
         "parent": "W", "fix": "only in up markets", "chosen_on": c}]))
    monkeypatch.setattr(manage, "ROOT", tmp_path)
    s = manage.rescued_from_longcheck({"strategies": []}, "2026-12-12", set())[0]
    assert s["chosen_on"] == c and "first 6 months" in s["about"]


def test_backfill_sets_periods_1_2_on_old_rescues_once():
    rs = lambda i, added, fix: {**_st(i, added=added, parent="P", origin="rescue"), "name": f"p · {fix}",
                                "about": f"Rescued by the 2-year check: P with one fix ({fix}), chosen on its first year"}
    doc = {"strategies": [rs("RS121001", "2026-12-10", "only in chop markets"), rs("RS121003", "2026-12-10", "4-hour chart"),
                          rs("RS121101", "2026-12-11", "only in up / down markets"), _st("G5"),
                          {**rs("RS121103", "2026-12-11", "exit"), "status": "retired"}]}
    run = {"at": "2026-12-10T21:00:00Z", "rescue": [{"rescued": True, "strategy": {"name": "p · only in up / down markets"},
                                                     "periods": _periods()}]}
    out = longcheck.backfill_chosen_on(doc, [run])
    by = {i: (c, how) for i, c, how in out}
    assert set(by) == {"RS121001", "RS121003", "RS121101"}
    assert by["RS121001"][0]["from"] == "2024-12-09" and by["RS121001"][0]["to"] == "2025-12-10"     # estimated
    assert by["RS121003"][0] is None and "chart" in by["RS121003"][1]                             # left for the chair
    assert by["RS121101"][0]["from"] == "2024-12-11T19:15:00Z" and by["RS121101"][0]["to"] == "2025-12-11T19:00:00Z"
    assert "chosen_on" not in doc["strategies"][3] and "chosen_on" not in doc["strategies"][4]
    snap = json.dumps(doc)
    assert longcheck.backfill_chosen_on(doc, [run]) == [("RS121003", None, by["RS121003"][1])]       # idempotent
    assert json.dumps(doc) == snap
    # a later 2-year check: periods inside the window are in-sample
    per = [{"from": "2024-12-20T00:00:00Z", "to": "2025-06-20T00:00:00Z"}, {"from": "2025-06-20T00:15:00Z", "to": "2025-12-20T00:00:00Z"},
           {"from": "2025-12-20T00:15:00Z", "to": "2026-06-20T00:00:00Z"}]
    longcheck.in_sample(per, by["RS121001"][0])
    assert [c["in_sample"] for c in per] == [True, True, False]


def test_beats_random_skips_seen_periods():
    own, rnd = [3.0, 1.0, 1.2, 3.0], [0.1, 0.2, 2.0, 0.1]
    v = longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [40] * 4)
    assert "better in 3 of 4 periods)" in v
    v = longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [40] * 4, [True, False, False, True])   # in-sample, 90-day test
    assert v.startswith("the entry adds") and "better in 1 of 2 periods judged; 2 in-sample or in the 90-day test" in v
    v = longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [40] * 4, [True, True, False, True])
    assert v.startswith("beats random entries") and "only 1 of 4 periods can be judged" in v
    v = longcheck.edge_verdict(1.0, 0.2, own, rnd, [], [40, 40, 5, 40], [True, False, False, False])
    assert "better in 2 of 2 periods judged; 1 in-sample or in the 90-day test, 1 with under 20 random trades not judged" in v


class _VixClock:
    """Market context whose VIX reading is >= 0 only from 00:00 to 06:00 UTC (a gate open a quarter of the time)."""
    def ctx(self, sym, now):
        return {"vix_day": 0.01 if now.hour < 6 else -0.02}


def _walk(days, coins, seed=1):
    import random
    r = random.Random(seed)
    out = {}
    for c in coins:
        px, rows = 100.0, []
        for i in range(days * 96):
            o, px = px, px * (1 + r.gauss(0, 0.004))
            rows.append({"t": TS(T0 + timedelta(minutes=15 * i)), "o": o, "h": max(o, px) * 1.002,
                         "l": min(o, px) * 0.998, "c": px, "v": 100.0 + r.random() * 50})
        out[c] = rows
    return out


def test_gate_share_counts_only_looks_where_the_when_condition_is_open():
    bars = _walk(6, ["BTC/USD", "ETH/USD"])
    gs = longcheck.gate_samples(bars, _VixClock(), T0 + timedelta(days=1), T0 + timedelta(days=6))
    s = {"id": "W", "family": "momentum", "check_every": 5, "set": {"when": [["vix_day", -0.01, 1e18]]}}
    assert abs(longcheck.gate_share(s, gs) - 0.25) < 0.03
    assert longcheck.gate_share({**s, "set": {}}, gs) == 1.0
    assert longcheck.gate_share({**s, "set": {**s["set"], "hours": ["asia"]}}, gs) > 0.8        # 0-7 UTC: mostly open
    assert longcheck.gate_share({**s, "set": {"regime": ["up"]}}, gs) == 0.0                   # no Bitcoin mood known
    days = longcheck.coin_days(bars, T0 + timedelta(days=1), T0 + timedelta(days=6))
    assert abs(longcheck.twin_looks(s, days, samples=gs) / longcheck.twin_looks(s, days) - 0.25) < 0.03


def test_twin_of_a_gated_strategy_trades_about_as_often_as_it():
    """W121103's twin made 103 trades to its 247: its chance per look ignored the VIX gate."""
    bars = _walk(22, ["BTC/USD", "ETH/USD", "SOL/USD"])
    quick = {"time_stop_hours": 1, "time_stop_min_gain": 9.99, "max_positions": 10, "position_pct": 0.05,
             "cooldown_hours_after_loss": 0, "when": [["vix_day", -0.01, 1e18]]}
    s = {"id": "W", "name": "w", "family": "random", "check_every": 15, "set": {**quick, "rand_pct": 0.05, "rand_seed": 1}}
    run = lambda vs: run_backtest(bars, P, variants=vs, candle=timedelta(minutes=15), warmup_days=2,
                                  timeline=_VixClock())["trades"]
    n = lambda trs: sum(1 for t in trs if t["side"] == "sell")
    own = n(run([s])["W"])
    start, end = T0 + timedelta(days=2, minutes=15), T0 + timedelta(days=22)
    days = longcheck.coin_days(bars, start, end)
    gs = longcheck.gate_samples(bars, _VixClock(), start, end)
    new = longcheck.twins(s, own, looks=longcheck.twin_looks(s, days, None, P, gs))[0]
    old = longcheck.twins(s, own, looks=longcheck.twin_looks(s, days, None, P))[0]
    got = run([new, {**old, "id": "OLD"}])
    assert own > 50
    assert 0.75 * own <= n(got[new["id"]]) <= 1.3 * own
    assert n(got["OLD"]) < 0.5 * own


# ---------- B3: Bitcoin's move taken out
def _daily_bars(btc_ret, coin_ret, start=date(2025, 1, 1)):
    """15-minute candles, flat within each day, whose daily closes follow the given daily returns."""
    out = {}
    for sym, rets in (("BTC/USD", btc_ret), ("ETH/USD", coin_ret)):
        px, rows = 100.0, []
        for d, r in enumerate(rets):
            px *= 1 + r
            day = datetime(start.year, start.month, start.day, tzinfo=timezone.utc) + timedelta(days=d)
            rows += [{"t": TS(day + timedelta(minutes=15 * i)), "o": px, "h": px, "l": px, "c": px, "v": 1.0}
                     for i in range(96)]
        out[sym] = rows
    return out


def _btc_rets(n):
    return [0.0] + [((k * 7) % 11 - 5) / 100 for k in range(1, n)]


def test_beta_uses_only_the_30_days_before_the_entry_day():
    b = _btc_rets(60)
    pr = hedge.Prices(_daily_bars(b, [0.8 * x for x in b]))
    assert abs(pr.beta("ETH/USD", date(2025, 2, 10)) - 0.8) < 1e-9
    assert pr.beta("ETH/USD", date(2025, 1, 15)) == 1.0                     # under 20 days of returns
    pr = hedge.Prices(_daily_bars(b, [3 * x for x in b]))
    assert pr.beta("ETH/USD", date(2025, 2, 10)) == 1.5                     # clipped
    late = b[:40] + [0.5] + b[41:]                                          # a huge Bitcoin day on the entry day
    pr = hedge.Prices(_daily_bars(late, [0.8 * x for x in b]))
    assert abs(pr.beta("ETH/USD", date(2025, 2, 10)) - 0.8) < 1e-9


def test_hedged_result_per_trade_longs_shorts_and_bitcoin_left_out():
    b = _btc_rets(60)
    bars = _daily_bars(b, [0.8 * x for x in b])
    pr = hedge.Prices(bars)
    exit_t = datetime(2025, 2, 12, 12, tzinfo=timezone.utc)
    entry_t = exit_t - timedelta(hours=48)
    btc = (pr.btc_at(exit_t) / pr.btc_at(entry_t) - 1) * 100
    assert btc != 0
    beta = pr.beta("ETH/USD", entry_t.date())
    long_ = {"side": "sell", "symbol": "ETH/USD", "ts": exit_t.isoformat(), "held_hours": 48.0, "pnl_pct": 0.05}
    short = {**long_, "side": "cover", "held_hours": 47.999}                # rounded hours still find the entry candle
    rows = hedge.rows([long_, short, {**long_, "symbol": "BTC/USD"}, {"side": "buy", "symbol": "ETH/USD"}], pr)
    assert len(rows) == 2 and rows[0]["day"] == "2025-02-10"
    assert abs(rows[0]["hedged"] - (5 - beta * btc - 0.2 * beta)) < 1e-9
    assert abs(rows[1]["hedged"] - (5 + beta * btc - 0.2 * beta)) < 1e-9


def test_day_clustered_t():
    r = lambda day, x: {"day": day, "hedged": x, "pct": x, "btc_pct": 0.0, "beta": 1.0}
    rs = [r("a", 1.0), r("a", 1.0), r("b", 2.0), r("c", 0.0)]
    m = 1.0
    g = {"a": 0.0, "b": 1.0, "c": -1.0}
    v = 3 / 2 * sum(x * x for x in g.values()) / 16
    assert hedge.day_t(rs) == round(m / v ** 0.5, 2)
    same_day = [r("a", 1.0), r("a", 3.0)]
    assert hedge.day_t(same_day) is None                                    # one day is one observation
    assert hedge.summary(rs)["n"] == 4 and hedge.summary(rs)["hedged"] == 1.0


def test_p12100102_short_verdict():
    assert hedge.short_verdict([0.5, 0.2, -0.1, 0.3], 0.25, -0.4).startswith("passes")
    assert hedge.short_verdict([0.5, -0.2, -0.1, 0.3], 0.25, -0.4).startswith("fails")        # 2 of 4 periods
    assert hedge.short_verdict([0.5, 0.2, None, 0.3], 0.25, 0.3).startswith("fails")          # doesn't beat SR


def _year_rows(means, n=120, days=60):
    return {y: [{"day": f"{y}-{1 + k % 12:02d}-{1 + k % days % 28:02d}", "hedged": m + (0.5 if k % 2 else -0.5)}
                for k in range(n)] for y, m in means.items()}


def test_p12120101_momentum_verdict():
    yrs = (2020, 2021, 2022, 2023, 2024)
    good = _year_rows(dict(zip(yrs, (0.9, 0.8, -0.1, 0.7, 0.9))) | {2025: -3.0})
    yard = _year_rows(dict(zip(yrs, (0.1, 0.2, -0.6, 0.1, 0.2))))
    text, c = hedge.momentum_verdict(good, yard)
    assert text.startswith("passes") and c["years_won"] == 4 and c["years_beat"] == 5 and c["n"] == 600
    assert c["best_year"] == 2020 and c["t"] >= 2.7                       # 2025 (information only) is ignored
    assert hedge.momentum_verdict({y: v[:90] for y, v in good.items()}, yard)[0].startswith("failed")   # 450 trades
    thin = {y: v[:40] for y, v in yard.items()}                            # yardstick under 50 trades: not a beat
    text, c = hedge.momentum_verdict(good, thin)
    assert text.startswith("failed") and c["years_beat"] == 0 and "NOT beats hedged Y~H48" in text
    two = _year_rows(dict(zip(yrs, (3.0, 2.0, -0.5, -0.4, -0.3))))         # one great year carries it
    text, c = hedge.momentum_verdict(two, yard)
    assert text.startswith("failed") and "NOT hedged > 0 in 2 of 5" in text


def _trades(sym, side, entries, hold_h, pnl):
    out = []
    for t0 in entries:
        out.append({"side": "buy" if side == "sell" else "short", "symbol": sym, "ts": t0.isoformat()})
        out.append({"side": side, "symbol": sym, "ts": (t0 + timedelta(hours=hold_h)).isoformat(), "held_hours": hold_h,
                    "pnl_pct": pnl})
    return out


def test_2_year_check_hedged_table_and_readme(tmp_path):
    b = _btc_rets(60)
    pr = hedge.Prices(_daily_bars(b, [0.8 * x for x in b]))
    days = [datetime(2025, 2, d, 1, tzinfo=timezone.utc) for d in range(1, 20)]
    per_res = [{"trades": {"S1": _trades("ETH/USD", "cover", days, 24, 0.02), "SR": _trades("ETH/USD", "cover", days, 24, -0.01),
                           "L": _trades("ETH/USD", "sell", days, 24, 0.02)}} for _ in range(4)]
    vs = [{"id": "SR", "name": "random shorts", "set": {"side": "short"}}, {"id": "S1", "name": "s", "set": {"side": "short"}},
          {"id": "L", "name": "long", "set": {}}, {"id": "S1~H48", "name": "h", "slow_of": "S1", "set": {"side": "short"}}]
    rows = longcheck.hedge_table(vs, per_res, pr)
    assert [r["id"] for r in rows] == ["SR", "S1"] and rows[0]["verdict"].startswith("yardstick")
    assert rows[1]["n"] == 76 and len(rows[1]["periods"]) == 4 and rows[1]["verdict"].startswith("passes")
    per = [{"from": "2025-01-01", "to": "2025-07-01", "n": 3, "return_pct": 4.0, "pf": 2.0}] * 4
    longcheck.write({"days": 730, "from": "2025-01-01T00:00:00Z", "to": "2026-12-01T00:00:00Z", "coins": 3,
                     "results": [{"id": "Q", "name": "q", "return_90d": None, "avg_period_return_pct": 4.0, "closed": 60,
                                  "profit_factor": 1.2, "periods": per, "holds_up": True}], "hedged": rows}, tmp_path)
    md = (tmp_path / "README.md").read_text()
    assert "taken out (idea P12100102)" in md and "| S1. s |" in md and "left out" in md


def test_deep_check_hedged_table_and_readme(tmp_path):
    b = _btc_rets(60)
    pr = hedge.Prices(_daily_bars(b, [0.8 * x for x in b]))
    days = [datetime(2025, 2, d, 1, tzinfo=timezone.utc) for d in range(1, 20)]
    yrs = [2020, 2021]
    res = [{"trades": {"W121103~H48~no-vix_day": _trades("ETH/USD", "sell", days, 48, 0.03),
                       "Y~H48": _trades("ETH/USD", "sell", days, 48, 0.0), "G5": _trades("ETH/USD", "sell", days, 48, 0.0)}}
           for _ in yrs]
    strats = [{"id": i, "name": i} for i in ("W121103~H48~no-vix_day", "Y~H48", "G5")]
    rows = deepcheck.hedge_table(strats, res, yrs, pr)
    assert [r["id"] for r in rows] == ["W121103~H48~no-vix_day", "Y~H48"]
    assert rows[0]["verdict"].startswith("failed") and rows[0]["judged"]["n"] == 38 and rows[1]["verdict"].startswith("yardstick")
    out = {"at": "x", "from": "2020-01-10T00:00:00Z", "coins": ["BTC/USD"], "years": yrs, "btc": [1.0, 2.0], "rows": [],
           "hedged": rows}
    deepcheck.write(out, tmp_path)
    md = (tmp_path / "README.md").read_text()
    assert "taken out (idea P12120101)" in md and "| W121103~H48~no-vix_day." in md


def test_deep_check_always_runs_the_declared_tries_and_their_yardstick(tmp_path, monkeypatch):
    (tmp_path / "longcheck").mkdir()
    (tmp_path / "longcheck" / "results.json").write_text(json.dumps({"results": [], "slow_exit": [{"id": "Y", "trades": 2119}]}))
    (tmp_path / "longcheck" / "rescued.json").write_text("[]")
    pool = [{"id": "W121103", "name": "w", "family": "momentum", "check_every": 5, "set": {"when": [["vix_day", -0.01, 1e18]]}},
            {"id": "RV261211108", "name": "rv", "family": "vol_spike", "check_every": 5, "set": {}},
            {"id": "Y", "name": "y", "family": "random", "check_every": 5, "set": {"rand_pct": 0.01}}]
    monkeypatch.setattr(deepcheck, "load", lambda: {"strategies": pool})
    got = {s["id"]: (s, n) for s, n in deepcheck.finalists(tmp_path)}
    assert set(got) == {"W121103~H48", "RV261211108~H48", "Y~H48"} and got["Y~H48"][1] == 2119
    g = deepcheck.without_gate(got["W121103~H48"][0])
    assert g["id"] == deepcheck.HEDGE_TRIES[0] and g["set"]["when"] == [] and g["set"]["time_stop_hours"] == 48
