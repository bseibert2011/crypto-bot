from datetime import datetime, timedelta, timezone

from bot.lab import longcheck
from bot.lab.backtest import run_backtest
from tests.test_core import P

T0 = datetime(2025, 1, 1, tzinfo=timezone.utc)


def test_periods_count_trades_by_when_they_opened():
    end = T0 + timedelta(days=400)
    t = lambda days, pnl, held=0: {"side": "sell", "ts": (T0 + timedelta(days=days)).isoformat(), "pnl": pnl, "held_hours": held}
    per = longcheck.periods([t(10, 5), t(10, -2), t(150, 3), t(201, 4, held=48), t(390, -1)], T0, end)
    assert [c["n"] for c in per] == [2, 2, 0, 1] and per[0]["pnl"] == 3 and per[0]["pf"] == 2.5
    assert per[1]["from"] < per[2]["from"]


def test_verdict_needs_3_of_4_periods_and_enough_trades():
    per = [{"pnl": 5}, {"pnl": 3}, {"pnl": -1}, {"pnl": 2}]
    assert longcheck.verdict({"profit_factor": 1.3, "closed": 80}, per)["holds_up"]
    assert not longcheck.verdict({"profit_factor": 1.3, "closed": 30}, per)["holds_up"]
    assert not longcheck.verdict({"profit_factor": 1.3, "closed": 80}, per[:2] + [{"pnl": -1}, {"pnl": -2}])["holds_up"]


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
    per = [{"from": "2025-01-01", "to": "2025-07-01", "n": 3, "pnl": 4.0, "pf": 2.0}] * 4
    out = {"days": 730, "from": "2025-01-01T00:00:00Z", "to": "2026-12-01T00:00:00Z", "coins": 3,
           "results": [{"id": "Q", "name": "q", "return_90d": None, "return_pct": 5.0, "closed": 60, "profit_factor": 1.2,
                        "periods": per, "holds_up": True}]}
    longcheck.write(out, tmp_path)
    assert "**yes**" in (tmp_path / "README.md").read_text()
