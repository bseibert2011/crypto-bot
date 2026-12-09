from datetime import datetime, timedelta, timezone

from bot.lab import longcheck
from bot.lab.backtest import run_backtest
from tests.test_core import P

T0 = datetime(2025, 1, 1, tzinfo=timezone.utc)


def test_pooled_profit_factor_and_slicing():
    sell = lambda pnl: {"side": "sell", "pnl": pnl}
    assert longcheck.pooled([[sell(5), sell(-2)], [sell(3), {"side": "buy", "pnl": None}]]) == (4.0, 3)
    bars = {"X/USD": [{"t": "2025-01-01T00:00:00Z"}, {"t": "2025-01-02T00:00:00Z"}, {"t": "2025-01-03T00:00:00Z"}]}
    out = longcheck.slice_bars(bars, datetime(2025, 1, 2, tzinfo=timezone.utc), datetime(2025, 1, 3, tzinfo=timezone.utc))
    assert [b["t"] for b in out["X/USD"]] == ["2025-01-02T00:00:00Z"]


def test_verdict_needs_3_of_4_periods_and_enough_trades():
    per = [{"return_pct": 5}, {"return_pct": 3}, {"return_pct": -1}, {"return_pct": 2}]
    assert longcheck.verdict(per, 1.3, 80)["holds_up"]
    assert not longcheck.verdict(per, 1.3, 30)["holds_up"]
    assert not longcheck.verdict(per[:2] + [{"return_pct": -1}, {"return_pct": -2}], 1.3, 80)["holds_up"]


def test_engine_runs_on_15_minute_candles():
    bars = []
    px = 100.0
    for i in range(24 * 4 * 12):
        o, px = px, px * (1.002 if i % 40 < 30 else 0.995)
        bars.append({"t": (T0 + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": max(o, px) * 1.001,
                     "l": min(o, px) * 0.999, "c": px, "v": 100.0 * (3 if i % 40 == 29 else 1)})
    v = [{"id": "Y", "name": "random", "family": "random", "check_every": 5, "set": {"rand_pct": 0.05}}]
    out = run_backtest({"BTC/USD": bars}, P, variants=v, candle=timedelta(minutes=15), warmup_days=9)
    assert out["results"][0]["id"] == "Y" and out["days"] > 2


def test_report_is_written(tmp_path):
    per = [{"from": "2025-01-01", "to": "2025-07-01", "n": 3, "return_pct": 4.0, "pf": 2.0}] * 4
    out = {"days": 730, "from": "2025-01-01T00:00:00Z", "to": "2026-12-01T00:00:00Z", "coins": 3,
           "results": [{"id": "Q", "name": "q", "return_90d": None, "avg_period_return_pct": 4.0, "closed": 60,
                        "profit_factor": 1.2, "periods": per, "holds_up": True}]}
    longcheck.write(out, tmp_path)
    assert "**yes**" in (tmp_path / "README.md").read_text()


def test_parallel_run_gives_the_same_results_as_one_run():
    from bot.lab.backtest import run_parallel
    bars = []
    px = 100.0
    for i in range(24 * 4 * 12):
        o, px = px, px * (1.002 if i % 40 < 30 else 0.995)
        bars.append({"t": (T0 + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": max(o, px) * 1.001,
                     "l": min(o, px) * 0.999, "c": px, "v": 100.0 * (3 if i % 40 == 29 else 1)})
    vs = [{"id": f"Y{i}", "name": "random", "family": "random", "check_every": 15, "set": {"rand_pct": 0.05, "rand_seed": i}}
          for i in range(6)]
    one = run_backtest({"BTC/USD": bars}, P, variants=vs, candle=timedelta(minutes=15))
    par = run_parallel({"BTC/USD": bars}, P, vs, workers=3, candle=timedelta(minutes=15))
    key = lambda o: sorted((r["id"], r["value"], r["closed"]) for r in o["results"])
    assert key(one) == key(par) and set(par["trades"]) == {v["id"] for v in vs}


def _s(sid, fam="breakout", every=15, **st):
    return {"id": sid, "name": sid, "family": fam, "check_every": every, "set": st, "status": "active"}


def test_pick_keeps_one_strategy_per_entry_idea_and_skips_what_it_cant_judge():
    doc = {"strategies": [_s("A"), _s("Y", "random"), _s("Z", "random"),
                          _s("P1", side="short", conds=[["spx_1h", -1e18, -0.002]], stop_atr=2.0),
                          _s("P2", every=5, side="short", conds=[["spx_1h", -1e18, -0.002]], stop_atr=3.0, take_profit_r=2.5),
                          _s("P3", side="short", conds=[["spx_1h", -1e18, -0.004]]),
                          _s("Q1", "vol_spike", spike_pct=0.02, fee=0.0005), _s("Q2", "vol_spike", spike_pct=0.02),
                          _s("OI", "early_signs", conds=[["oi_24h", 0.1, 1e18]]), _s("FAST", every=1)]}
    res = [{"id": i, "return_pct": r, "closed": 40} for i, r in
           [("P2", 30), ("P1", 25), ("P3", 20), ("Q1", 15), ("Q2", 15), ("OI", 50), ("A", -5), ("Y", -40), ("Z", -50)]]
    picked, skipped = longcheck.pick(doc, res, 12)
    assert [s["id"] for s in picked] == ["A", "Y", "Z", "P2", "P3", "Q1"]      # P1 = P2's entry, Q2 = Q1's
    assert {s["id"] for s, _ in skipped} == {"OI", "FAST"}
    assert [s["id"] for s in longcheck.pick(doc, res, 2)[0]] == ["A", "Y", "Z", "P2", "P3"]
    doc["strategies"].append({**_s("UC1", "us_close_fade", at_hour_et=16), "long_check": True})   # no 90-day result needed
    assert [s["id"] for s in longcheck.pick(doc, res, 2)[0]] == ["A", "Y", "Z", "UC1", "P2", "P3"]


def test_unseen_periods_leave_out_the_90_day_window_and_the_rule_is_unchanged():
    per = [{"from": "2024-12-08T00:00:00Z", "to": "2025-06-09T00:00:00Z", "return_pct": -5.0},
           {"from": "2025-06-09T00:00:00Z", "to": "2025-12-08T00:00:00Z", "return_pct": 2.0},
           {"from": "2025-12-08T00:00:00Z", "to": "2026-06-09T00:00:00Z", "return_pct": 4.0},
           {"from": "2026-06-09T00:00:00Z", "to": "2026-12-08T00:00:00Z", "return_pct": 30.0}]
    flags = longcheck.overlaps(per, ("2026-09-10T02:30:00Z", "2026-12-09T02:25:00Z"))
    assert flags == [False, False, False, True]
    for c, o in zip(per, flags):
        c["overlaps_90d"] = o
    assert longcheck.unseen(per) == {"unseen_periods": 3, "unseen_avg_pct": 0.3, "unseen_profitable": 2}
    assert longcheck.verdict(per, 1.3, 80)["holds_up"]                  # 3 of 4 still counts, as Brandon's rule says
    assert longcheck.overlaps(per, None) == [False] * 4


def test_costly_coins_are_listed_not_dropped(tmp_path, monkeypatch):
    from bot.lab import venue
    f = tmp_path / "c.json"
    f.write_text('{"updated": "2026-12-09T03:00:00Z", "contracts": {"BTC": {"contract_size": 0.01, "price": 90000}, '
                 '"DOT": {"contract_size": 100, "price": 0.5}}}')
    monkeypatch.setattr(venue, "PATH", f)
    monkeypatch.setitem(venue._cache, "data", None)
    out = longcheck.costly(["BTC/USD", "DOT/USD", "ARB/USD"])
    assert list(out) == ["DOT/USD"] and out["DOT/USD"] > 0.3        # $50 contract: $0.15 is 0.3% on its own
    assert venue.info(f) == {"from": "saved file", "updated": "2026-12-09T03:00:00Z", "contracts": 2}
    monkeypatch.setitem(venue._cache, "data", None)


def test_check_never_rewrites_the_contract_list():
    import inspect
    assert "refresh(" not in inspect.getsource(longcheck.main)


def test_report_shows_unseen_periods_and_what_it_cant_judge(tmp_path):
    per = [{"from": f"202{5 + k // 2}-0{1 + k}-01", "to": "2026-12-01", "n": 3, "return_pct": 4.0, "pf": 2.0,
            "overlaps_90d": k == 3} for k in range(4)]
    out = {"days": 730, "from": "2025-01-01T00:00:00Z", "to": "2026-12-01T00:00:00Z", "coins": 3, "n_coins": 3,
           "coin_list": ["BTC/USD", "DOT/USD", "ETH/USD"], "costly_coins": {"DOT/USD": 0.42}, "commit": "abc123",
           "venue": {"from": "saved file", "contracts": 29, "updated": None},
           "not_checked": [{"id": "C", "name": "c", "why": "looks every minute (live lab only)"}],
           "results": [{"id": "Q", "name": "q", "return_90d": 5.0, "avg_period_return_pct": 4.0, "closed": 60,
                        "profit_factor": 1.2, "periods": per, "holds_up": True, **longcheck.unseen(per)}]}
    longcheck.write(out, tmp_path)
    txt = (tmp_path / "README.md").read_text()
    assert "+4.0% / 3 of 3" in txt and "(3)*" in txt and "C (looks every minute" in txt and "DOT 0.42%" in txt
    assert "abc123" in txt


def test_must_also_win_in_the_periods_it_was_not_picked_on():
    per = [{"return_pct": -1, "overlaps_90d": False}, {"return_pct": 5, "overlaps_90d": False},
           {"return_pct": 4, "overlaps_90d": False}, {"return_pct": 9, "overlaps_90d": True}]
    assert longcheck.holds(per, 1.3, 80)["holds_up"]
    per[1]["return_pct"] = -2                       # 3 of 4 profitable? no: only 2 -> fails anyway
    assert not longcheck.holds(per, 1.3, 80)["holds_up"]
    per = [{"return_pct": 5, "overlaps_90d": False}, {"return_pct": -1, "overlaps_90d": False},
           {"return_pct": -2, "overlaps_90d": False}, {"return_pct": 9, "overlaps_90d": True}]
    assert not longcheck.holds(per, 1.3, 80)["holds_up"]
