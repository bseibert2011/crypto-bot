"""Idea panel 2026-12-10: deep check with market context, contract costs in the right units, the slow exit (H48),
protected controls and finished stock bars only."""
import json
from datetime import datetime, timedelta, timezone

from bot.lab import context, deepcheck, longcheck, manage, venue
from bot.lab.backtest import run_backtest
from tests.test_core import P

T0 = datetime(2025, 1, 1, tzinfo=timezone.utc)


def _bars(n=24 * 4 * 12, start=T0):
    bars, px = [], 100.0
    for i in range(n):
        o, px = px, px * (1.002 if i % 40 < 30 else 0.995)
        bars.append({"t": (start + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o,
                     "h": max(o, px) * 1.001, "l": min(o, px) * 0.999, "c": px, "v": 100.0})
    return bars


# ---------- costs: coins quoted per 1,000 tokens, and old prices
def test_contract_fee_uses_todays_contract_value(monkeypatch):
    monkeypatch.setitem(venue._cache, "data", {"PEPE": {"contract_size": 100000, "price": 0.0036},
                                               "ETH": {"contract_size": 0.1, "price": 1500.0}})
    c = venue.cost("PEPE/USD", 3.6e-6)                       # spot price: 1,000 times smaller than the futures quote
    assert abs(c["fee"] - (0.0005 + 0.15 / 360)) < 1e-9
    assert abs(venue.contract_value("PEPE/USD", 3.6e-6) - 360) < 1e-6
    assert venue.cost("ETH/USD", 130.0) == venue.cost("ETH/USD") == venue.cost("ETH/USD", 1500.0)   # 2020 prices
    assert abs(venue.contract_value("ETH/USD", 130.0) - 13.0) < 1e-9       # whole contracts still use that day's price


# ---------- the deep check can run strategies that read market context
def test_cant_deepcheck_names_missing_history_and_keeps_daily_ones():
    s = lambda fam, **st: {"id": fam, "name": fam, "family": fam, "check_every": 15, "set": st}
    assert "funding" in deepcheck.cant_deepcheck(s("crowded_fade"))
    assert "spx_day" in deepcheck.cant_deepcheck(s("strength", when=[["spx_day", 0, 1e18]]))
    assert deepcheck.cant_deepcheck(s("flush_bounce")) is None
    assert deepcheck.cant_deepcheck(s("strength", when=[["ret7", -1, 0]])) is None


def test_without_gate_drops_only_the_missing_condition():
    w = {"id": "W", "name": "w", "family": "strength", "check_every": 15,
         "set": {"side": "short", "when": [["spx_day", 0, 1e18], ["ret7", -1, 0]]}}
    g = deepcheck.without_gate(w)
    assert g["id"] == "W~no-spx_day" and g["set"]["when"] == [["ret7", -1, 0]] and deepcheck.cant_deepcheck(g) is None
    assert deepcheck.without_gate({**w, "set": {"conds": [["spx_1h", 0, 1]]}}) is None     # the signal itself needs it


def test_finalists_include_strategies_that_hold_up_and_rescues(tmp_path, monkeypatch):
    lc = tmp_path / "longcheck"
    lc.mkdir()
    (lc / "results.json").write_text(json.dumps({
        "at": "2026-12-10T03:19:23Z", "commit": "abc",
        "results": [{"id": "H", "holds_up": True, "closed": 80}, {"id": "Y", "holds_up": True}, {"id": "F", "holds_up": False}],
        "edge_check": [{"id": "E", "verdict": "the entry adds +1.0% a trade"}],
        "rescue": [{"id": "R~exit", "rescued": True, "closed": 60,
                    "strategy": {"id": "R~exit", "name": "r", "family": "random", "check_every": 15, "set": {}}}]}))
    (lc / "rescued.json").write_text("[]")
    pool = [{"id": i, "name": i, "family": "random", "check_every": 15, "set": {}} for i in ("H", "Y", "F", "E")]
    monkeypatch.setattr(deepcheck, "load", lambda: {"strategies": pool})
    ids = [s["id"] for s, _ in deepcheck.finalists(tmp_path)]
    assert ids == ["E", "H", "R~exit"]                          # never a control, never a failure
    assert deepcheck.longcheck_source(tmp_path) == {"at": "2026-12-10T03:19:23Z", "commit": "abc"}


def test_never_fired_is_not_a_verdict():
    yrs = [{"ret": 0.0, "n": 0, "own": None, "rand": -0.5, "btc": 10} for _ in range(5)]
    assert deepcheck.verdict(yrs).startswith("never fired")


def test_deep_timeline_builds_daily_context_from_15_minute_candles(monkeypatch):
    class NoDaily:
        def bars(self, *a, **k):
            raise RuntimeError("offline")
    monkeypatch.setattr(context.Sources, "fear_greed", lambda self: [("2025-01-01", 20)])
    start = T0
    tl = deepcheck.deep_timeline(NoDaily(), ["BTC/USD"], {"BTC/USD": _bars(24 * 4 * 12)}, start,
                                 start + timedelta(days=12), log=lambda m: None)
    late = tl.ctx("BTC/USD", start + timedelta(days=11, hours=1))
    assert late["ret3"] is not None and late["ret7"] is not None and late["fng"] == 20
    early = tl.ctx("BTC/USD", start + timedelta(hours=20))      # day 0 hasn't finished: nothing known yet
    assert early["ret3"] is None


def test_flush_bounce_fires_only_with_context():
    bars = []
    px = 100.0
    for i in range(24 * 4 * 14):                              # flat, then a 25% flush over 3 days, then a bounce
        d = i / 96
        o = px
        px = px * (0.9992 if 7 <= d < 10 else 1.0008 if d >= 10 else 1.0)
        bars.append({"t": (T0 + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o,
                     "h": max(o, px) * 1.001, "l": min(o, px) * 0.999, "c": px, "v": 100.0 * (3 if i % 7 == 0 else 1)})
    v = [{"id": "G", "name": "flush", "family": "flush_bounce", "check_every": 15,
          "set": {"flush_pct": 0.15, "max_rebound": 0.5, "fb_vol": 0.0}}]
    daily = {"BTC/USD": [{k: b[k] for k in ("t", "o", "h", "l", "c", "v")} for b in
                         __import__("bot.lab.engine", fromlist=["aggregate"]).aggregate(bars, 1440)]}
    tl = context.Timeline(daily=daily)
    without = run_backtest({"BTC/USD": bars}, P, variants=v, candle=timedelta(minutes=15), warmup_days=2)
    with_ctx = run_backtest({"BTC/USD": bars}, P, variants=v, candle=timedelta(minutes=15), warmup_days=2, timeline=tl)
    n = lambda o: sum(1 for t in o["trades"]["G"] if t["side"] == "buy")
    assert n(without) == 0 and n(with_ctx) > 0


# ---------- the slow exit
def test_slow_exit_versions_one_per_entry_idea():
    vs = [{"id": "A", "name": "a", "family": "breakout", "check_every": 15, "set": {}},
          {"id": "Y", "name": "y", "family": "random", "check_every": 5, "set": {"rand_pct": 0.01}},
          {"id": "S1", "name": "s", "family": "momentum", "check_every": 5, "set": {"side": "short", "take_profit_r": 2.0}},
          {"id": "S2", "name": "s", "family": "momentum", "check_every": 5, "set": {"side": "short", "take_profit_r": 3.0}},
          {"id": "S1@4h", "name": "s", "family": "momentum", "check_every": 5, "chart_of": "S1", "set": {"chart": 240}}]
    out = longcheck.slow_exit_versions(vs, P)
    assert [o["id"] for o in out] == ["Y~H48", "S1~H48"]          # S2 is the same entry as S1; no A, no chart versions
    st = out[1]["set"]
    assert st["stop_min"] == st["stop_max"] == 0.08 and st["take_profit_r"] is None and st["time_stop_hours"] == 48
    assert st["fixed_stop"] and st["side"] == "short" and out[1]["slow_of"] == "S1"


def test_h48_always_closes_at_48_hours_or_its_stop():
    v = [{"id": "Y~H48", "name": "y", "family": "random", "check_every": 15,
          "set": {"rand_pct": 0.05, **longcheck.H48, "position_pct": 0.1, "max_positions": 6}}]
    out = run_backtest({"BTC/USD": _bars(24 * 4 * 20)}, P, variants=v, candle=timedelta(minutes=15), warmup_days=2)
    sells = [t for t in out["trades"]["Y~H48"] if t["side"] == "sell"]
    assert sells and all(t["reason"] in ("time", "stop") for t in sells)
    assert all(t["held_hours"] >= 48 for t in sells if t["reason"] == "time")


def test_slow_exit_table_compares_with_same_side_random():
    sell = lambda x: {"side": "cover", "pnl_pct": x}
    per_res = [{"trades": {"S": [sell(0.01)], "S~H48": [sell(0.02)], "SR~H48": [sell(-0.01)]}} for _ in range(4)]
    vs = [{"id": "S~H48", "name": "s", "slow_of": "S", "set": {"side": "short"}}]
    row = longcheck.slow_exit_table(vs, per_res, [True, True, True, False])[0]
    assert row["random_id"] == "SR~H48" and row["h48"] == 2.0 and row["own"] == 1.0 and row["random_unseen"] == -1.0


def test_edge_verdict_says_when_it_beats_random_only_on_average():
    v = longcheck.edge_verdict(0.69, -0.60, [1.32, 1.32, 0.91, -0.56], [-2.12, -1.1, 1.37, -0.18], [])
    assert "on average" in v and "2 of 4" in v and "the entry adds" not in v


# ---------- controls are never retired
def test_random_controls_are_never_retired():
    doc = {"strategies": [{"id": i, "name": i, "status": "active", "added": "2026-12-01", "family": "random",
                           "check_every": 5, "set": {}} for i in ("A", "SR", "L7")]}
    live = {"results": [{"id": "A", "return_pct": 0.0, "closed": 30}, {"id": "SR", "return_pct": -80.0, "closed": 40},
                        {"id": "L7", "return_pct": -80.0, "closed": 40}]}
    new, ch = manage.decide(doc, {}, live, "2026-12-10")
    assert ch == [] and all(s["status"] == "active" for s in new["strategies"])
    assert {"SR", "L7"} <= set(manage.CONTROLS) and "SR" in longcheck.CONTROLS


# ---------- the stock market: finished bars only, fetched every 5 minutes while it is open
def test_forming_stock_bar_is_dropped():
    now = datetime(2026, 12, 8, 15, 50, tzinfo=timezone.utc)
    t_done, t_forming = int(datetime(2026, 12, 8, 14, 30, tzinfo=timezone.utc).timestamp()), int(datetime(2026, 12, 8, 15, 30, tzinfo=timezone.utc).timestamp())

    class R:
        status_code = 200

        def json(self):
            return {"chart": {"result": [{"timestamp": [t_done, t_forming],
                                          "indicators": {"quote": [{"open": [1.0, 2.0], "close": [1.5, 2.5]}]}}]}}

    class S:
        def get(self, *a, **k):
            return R()
    out = context.Sources(hl=object(), session=S()).stocks("5d", now)
    assert [r[2] for r in out["spx"]] == [1.5]


def test_stock_bars_merge_and_refresh_only_in_market_hours():
    a = datetime(2026, 12, 8, 14, 30, tzinfo=timezone.utc)
    m = context.merge_stocks({"spx": [(a, 1, 1.0)]}, {"spx": [(a, 1, 1.1), (a + timedelta(hours=1), 1, 1.2)]})
    assert m["spx"] == [(a, 1, 1.1), (a + timedelta(hours=1), 1, 1.2)]

    class Src:
        calls = 0

        def stocks(self, period, now=None):
            Src.calls += 1
            return {"spx": [(a, 1, 1.3)]}
    col = context.Collector("/tmp", lambda: [], None, src=Src(), log=lambda m: None)
    assert col.refresh_stocks(datetime(2026, 12, 8, 16, 0, tzinfo=timezone.utc))       # Tuesday 11:00 ET
    assert not col.refresh_stocks(datetime(2026, 12, 8, 23, 0, tzinfo=timezone.utc))   # 18:00 ET
    assert not col.refresh_stocks(datetime(2026, 12, 25, 16, 0, tzinfo=timezone.utc))  # Christmas
    assert Src.calls == 1 and col._hist["stocks"]["spx"] == [(a, 1, 1.3)]


def test_slow_entry_real_needs_every_period_and_reaches_the_deep_check(tmp_path, monkeypatch):
    row = {"id": "B", "h48_periods": [0.5, 0.3, 0.1, 0.6], "random_periods": [-0.5, -0.5, -0.5, -0.5]}
    assert longcheck.slow_entry_real(row)
    assert not longcheck.slow_entry_real({**row, "h48_periods": [0.5, 0.3, -0.4, 0.6]})     # 0.1 short in one period
    assert not longcheck.slow_entry_real({**row, "id": "Y"})                               # never a control
    lc = tmp_path / "longcheck"
    lc.mkdir()
    (lc / "results.json").write_text(json.dumps({"results": [], "slow_exit": [{**row, "trades": 300}]}))
    (lc / "rescued.json").write_text("[]")
    pool = [{"id": "B", "name": "b", "family": "momentum", "check_every": 5, "set": {"take_profit_r": 2.0}}]
    monkeypatch.setattr(deepcheck, "load", lambda: {"strategies": pool})
    (s, n), = deepcheck.finalists(tmp_path)
    assert s["id"] == "B~H48" and n == 300 and s["set"]["time_stop_hours"] == 48 and s["set"]["take_profit_r"] is None
