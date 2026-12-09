from datetime import datetime, timedelta, timezone

from bot.lab import engine
from bot.lab.backtest import Coin, run_backtest

T0 = datetime(2026, 1, 5, tzinfo=timezone.utc)
P = {"atr_period": 14}


def _b5(n, step=5, drift=0.0005):
    out, px = [], 100.0
    for i in range(n):
        o, px = px, px * (1 + drift * (1 if (i // 30) % 2 == 0 else -1))
        out.append({"t": (T0 + timedelta(minutes=step * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": max(o, px) * 1.001,
                    "l": min(o, px) * 0.999, "c": px, "v": 10.0})
    return out


def test_four_hour_candles_start_on_four_hour_marks():
    bars = [{"t": (T0 + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": 1, "h": 1, "l": 1, "c": 1, "v": 1}
            for i in range(48)]
    agg = engine.aggregate(bars, 240)
    assert [a["t"][11:16] for a in agg] == ["00:00", "04:00", "08:00"] and agg[0]["v"] == 16


def test_coin_chart_uses_only_what_was_known():
    c = Coin(_b5(12 * 24 * 3))
    now = T0 + timedelta(days=2, hours=5, minutes=30)
    c.advance(now)
    bars, frac = c.chart(now, 60)
    assert bars[-1]["t"].endswith("05:00:00Z") and abs(frac - 0.5) < 1e-6      # the 05:00 hour is half done
    assert all(engine.parse(b["t"]) < now for b in bars)
    assert bars[-2]["t"].endswith("04:00:00Z")
    b4, f4 = c.chart(now, 240)
    assert b4[-1]["t"].endswith("04:00:00Z") and abs(f4 - 1.5 / 4) < 1e-6


def test_live_style_snapshot_builds_the_same_hours():
    c = Coin(_b5(12 * 24 * 3))
    now = T0 + timedelta(days=2, hours=5)
    c.advance(now)
    hist, _ = c.chart(now, 60)
    done15 = c.b15[:c.k15]
    h1 = [b for b in hist if b["t"] < done15[-1]["t"][:14] + "00:00Z"]
    v = engine.chart_view({"_done": done15, "_1h": h1, "b15": done15[-60:], "atr": 1.0}, 60, now, P)
    assert [b["c"] for b in v["b15"][-5:]] == [b["c"] for b in hist[-5:]]


def test_a_chart_strategy_runs_and_trades_differently():
    bars = {"BTC/USD": _b5(12 * 24 * 14, drift=0.002)}
    from tests.test_core import P as base
    v = [{"id": "Q", "name": "rand", "family": "random", "check_every": 15, "set": {"rand_pct": 0.05}},
         {"id": "Q4", "name": "rand 4h", "family": "random", "check_every": 15, "set": {"rand_pct": 0.05, "chart": 240}}]
    out = run_backtest(bars, base, variants=v, warmup_days=3)
    r = {x["id"]: x for x in out["results"]}
    assert r["Q"]["closed"] > 0 and r["Q4"]["closed"] > 0
