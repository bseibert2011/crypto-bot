import json
import random
from datetime import datetime, timedelta, timezone

import pytest

from bot.lab import backtest, engine, signals
from bot.lab.variants import VARIANTS, params_for
from bot.strategy import entry_signal
from tests.test_core import P

T0 = datetime(2026, 9, 1, tzinfo=timezone.utc)


def walk(n, seed, start=1.0, pump_every=None):
    r, px, out = random.Random(seed), start, []
    for i in range(n):
        o = px
        drift = 0.04 if pump_every and i % pump_every == pump_every - 1 else r.gauss(0.0002, 0.004)
        c = o * (1 + drift)
        v = 100 * (6 if drift > 0.03 else r.uniform(0.6, 1.4))
        out.append({"t": engine.iso(T0 + timedelta(minutes=5 * i)), "o": o, "h": max(o, c) * 1.002,
                    "l": min(o, c) * 0.998, "c": c, "v": v})
        px = c
    return out


@pytest.fixture(scope="module")
def market():
    n = 288 * 9
    return {"BTC/USD": walk(n, 1, 60000), "DOGE/USD": walk(n, 2, pump_every=150),
            "PEPE/USD": walk(n, 3, 1e-5, pump_every=230), "SOL/USD": walk(n, 4, 150)}


def test_aggregate_and_forming_candle():
    b5 = walk(5, 9)
    agg = engine.aggregate(b5, 15)
    assert [b["t"] for b in agg] == [engine.iso(T0), engine.iso(T0 + timedelta(minutes=15))]
    assert agg[0]["v"] == pytest.approx(sum(b["v"] for b in b5[:3]))
    done, forming, frac = engine.split_forming(agg, 15, T0 + timedelta(minutes=25))
    assert len(done) == 1 and forming["c"] == b5[4]["c"] and frac == pytest.approx(10 / 15)


def test_breakout_matches_contest_bot_on_finished_candles(market):
    c = backtest.Coin(market["DOGE/USD"])
    hits = 0
    for k in range(60, len(c.b15)):
        now = c.t15[k - 1] + timedelta(minutes=15)
        c.advance(now)
        b15 = c.b15[max(0, k - 60):k]
        trend = c.trend()
        lab = signals.breakout({"b15": b15, "frac": 1.0, "trend": trend, "btc_4h": 0.0}, P)
        h1 = [{"c": x} for x in c.c1h[:c.k1h]] if trend is not None else []
        bot = entry_signal(b15, h1 if len(h1) >= 50 else [], 0.0, P)
        # the contest bot judges the trend over a shorter window, so only compare when both see enough history
        if trend is not None:
            assert (lab is not None) == (bot is not None) or abs(c.c1h[c.k1h - 1] / c.ema1h[c.k1h - 1] - 1) < 0.01
        hits += lab is not None
    assert hits > 0


def test_backtest_runs_all_past_data_strategies(market):
    out = backtest.run_backtest(market, P)
    ids = {r["id"] for r in out["results"]}
    assert "C" not in ids and {"A", "B", "G", "K"} <= ids        # 1-minute strategy is live-only
    a = next(r for r in out["results"] if r["id"] == "A")
    assert a["closed"] + sum(1 for t in out["trades"]["A"] if t["side"] == "buy") > 0
    for vid, ts in out["trades"].items():
        times = [t["ts"] for t in ts]
        assert times == sorted(times)
        assert all(t["ts"] >= out["from"].replace("Z", "+00:00") for t in ts)
    json.dumps({k: v for k, v in out.items() if k != "trades"}, allow_nan=False)


def test_backtest_never_sees_the_future(market):
    cut = {s: b[:288 * 6] for s, b in market.items()}
    a = backtest.run_backtest(cut, P)["trades"]
    b = backtest.run_backtest(market, P)["trades"]
    end = cut["BTC/USD"][-1]["t"].replace("Z", "+00:00")
    for vid in a:
        early = [t for t in b[vid] if t["ts"] < end]
        assert [(t["ts"], t["symbol"], t["side"]) for t in a[vid] if t["ts"] < end] == [(t["ts"], t["symbol"], t["side"]) for t in early]


def test_report_files(market, tmp_path):
    out = backtest.run_backtest(market, P)
    backtest.write_report(out, tmp_path)
    assert "Current bot" in (tmp_path / "README.md").read_text()
    assert json.loads((tmp_path / "results.json").read_text())["results"]


def test_every_variant_has_known_family_and_valid_settings():
    for v in VARIANTS:
        assert v["family"] in signals.FAMILIES and v["check_every"] in (1, 5, 15)
        p = params_for(v, P)
        assert set(v["set"]) <= set(P) | {"use_trend", "use_btc_filter", "rsi_max", "spike_pct", "spike_vol"}
        assert p["start_cash"] == 500


class FakeAlpaca:
    """Serves 1-minute candles (and 15-min / 1-hour ones built from them) up to the clock."""
    def __init__(self, b1):
        self.b1, self.clock = b1, None

    def bars(self, symbols, tf, start, now):
        mins = {"1Min": 1, "15Min": 15, "1Hour": 60}[tf]
        out = {}
        for s in symbols:
            src = [b for b in self.b1.get(s, []) if start <= engine.parse(b["t"]) and engine.parse(b["t"]) + timedelta(minutes=1) <= now]
            agg = engine.aggregate(src, mins) if mins > 1 else src
            out[s] = [{k: v for k, v in b.items() if k != "_end"} for b in agg
                      if engine.parse(b["t"]) + timedelta(minutes=mins) <= now]
        return out

    def latest_quotes(self, symbols):
        q = {}
        for s in symbols:
            done = [b for b in self.b1.get(s, []) if engine.parse(b["t"]) + timedelta(minutes=1) <= self.clock]
            if done:
                q[s] = {"ap": done[-1]["c"], "bp": done[-1]["c"]}
        return q


def minute_walk(n, seed, start=1.0, pump_at=None):
    r, px, out = random.Random(seed), start, []
    for i in range(n):
        o = px
        d = 0.012 if pump_at and pump_at <= i < pump_at + 6 else r.gauss(0.00005, 0.0015)
        c = o * (1 + d)
        out.append({"t": engine.iso(T0 + timedelta(minutes=i)), "o": o, "h": max(o, c) * 1.0005, "l": min(o, c) * 0.9995,
                    "c": c, "v": 10 * (8 if d > 0.01 else r.uniform(0.7, 1.3))})
        px = c
    return out


def test_live_lab_minute_loop(tmp_path, monkeypatch):
    from bot.lab import live
    monkeypatch.setattr(live, "universe", lambda: ["BTC/USD", "DOGE/USD"])
    n = 60 * 24 * 4
    up = [{**b, "o": b["o"] * (1 + i * 2e-5), "c": b["c"] * (1 + i * 2e-5), "h": b["h"] * (1 + i * 2e-5), "l": b["l"] * (1 + i * 2e-5)}
          for i, b in enumerate(minute_walk(n, 5))]
    data = FakeAlpaca({"BTC/USD": minute_walk(n, 6, 60000), "DOGE/USD": up})
    pump = n - 120 + 2                                       # pump starts 2 minutes into a 15-min candle
    for i in range(pump, pump + 6):
        b = up[i]; b["c"] = b["o"] * 1.012; b["h"] = b["c"] * 1.0005; b["v"] = 200
        for j in range(i + 1, n):
            up[j] = {**up[j], **{k: up[j][k] * 1.012 for k in "ohlc"}}
    lab, cache, first_buy = live.Lab(tmp_path), {}, {}
    for i in range(n - 200, n - 60):
        now = T0 + timedelta(minutes=i)
        data.clock = now
        trades, prices = lab.minute(data, now, cache)
        for t in trades:
            if t["side"] == "buy":
                first_buy.setdefault(t["strategy"], now)
        lab.save(trades)
        sold = lab.stop_check(data, now + timedelta(seconds=30))
        lab.save(sold)
    assert "C" in first_buy and "A" in first_buy
    assert first_buy["C"] < first_buy["A"]                    # the 1-minute looker gets in sooner
    s = lab.summary(prices, T0 + timedelta(minutes=n - 60))
    assert len(s["results"]) == len(VARIANTS) and json.dumps(s, allow_nan=False)
    again = live.Lab(tmp_path)                                # restarts pick up the books
    assert again.books["C"].to_dict() == lab.books["C"].to_dict()
