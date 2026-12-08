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
