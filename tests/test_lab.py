import json
import random
from datetime import datetime, timedelta, timezone

import pytest

from bot.lab import backtest, engine, signals
from bot.lab.variants import EXTRA_SETTINGS, VARIANTS, params_for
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
    n = 288 * 16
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
    from bot.lab.variants import VARIANTS                        # every active strategy the past test can run
    want = {v["id"] for v in VARIANTS if v.get("check_every") != 1}
    assert "C" not in ids and "A" in ids and want <= ids         # 1-minute strategy is live-only
    a = next(r for r in out["results"] if r["id"] == "A")
    assert a["closed"] + sum(1 for t in out["trades"]["A"] if t["side"] == "buy") > 0
    for vid, ts in out["trades"].items():
        times = [t["ts"] for t in ts]
        assert times == sorted(times)
        assert all(t["ts"] >= out["from"].replace("Z", "+00:00") for t in ts)
    json.dumps({k: v for k, v in out.items() if k != "trades"}, allow_nan=False)


def test_backtest_never_sees_the_future(market):
    cut = {s: b[:288 * 12] for s, b in market.items()}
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
        assert set(v["set"]) <= set(P) | EXTRA_SETTINGS
        assert p["start_cash"] == (500 if v["id"] == "A" else variants_house()["start_cash"])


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
    assert "A" in first_buy
    if any(v["id"] == "C" for v in VARIANTS):                 # while the 1-minute looker is active (the daily job may retire it)
        assert "C" in first_buy and first_buy["C"] < first_buy["A"]    # it gets in sooner
    s = lab.summary(prices, T0 + timedelta(minutes=n - 60))
    assert len(s["results"]) == len(VARIANTS) and json.dumps(s, allow_nan=False)
    again = live.Lab(tmp_path)                                # restarts pick up the books
    assert again.books["A"].to_dict() == lab.books["A"].to_dict()


# ---------- Bitcoin trend filter
def test_btc_daily_filter_blocks_buys_unless_bitcoin_is_up():
    from tests.test_core import bar, flat
    b15 = flat(30) + [bar(30, 1.0, 1.06, 1.0, 1.05, v=300)]
    m = {"b15": b15, "frac": 1.0, "trend": True, "btc_4h": 0.0}
    p = {**P, "btc_daily": True}
    assert signals.breakout({**m, "btc_trend": True}, p) is not None
    assert signals.breakout({**m, "btc_trend": False}, p) is None
    assert signals.breakout({**m, "btc_trend": None}, p) is None
    assert signals.breakout({**m, "btc_trend": False}, P) is not None      # off by default


# ---------- daily lab job
from bot.lab import manage


def test_new_ideas_are_varied_valid_and_repeatable():
    a = manage.make_candidates("2026-12-08", set())
    b = manage.make_candidates("2026-12-08", set())
    assert a == b and len({c["id"] for c in a}) == len(a) and len(a) >= manage.NEW_PER_DAY - 2
    days = a + manage.make_candidates("2026-12-09", set()) + manage.make_candidates("2026-12-10", set())
    days += manage.make_candidates("2026-12-07", set())   # 4 days: with 18 families, 3 days held a single volume spike
    assert {c["family"] for c in days} == set(signals.FAMILIES) - {"random", "early_signs", "smart_money"}   # made elsewhere
    for c in a:
        assert set(c["set"]) <= set(P) | EXTRA_SETTINGS and c["check_every"] in (5, 15) and c["about"]
    assert manage.make_candidates("2026-12-09", set())[0]["set"] != a[0]["set"]


def _doc(*extra):
    base = [{"id": "A", "name": "Current bot", "status": "active", "added": "2026-12-01", "family": "breakout", "check_every": 15, "set": {}},
            {"id": "B", "name": "b", "status": "active", "added": "2026-12-01", "family": "breakout", "check_every": 5, "set": {}}]
    return {"strategies": base + list(extra)}


def _res(ret, closed=40, pf=1.5, h1=1.0, h2=1.0, dd=-10.0):
    return {"return_pct": ret, "closed": closed, "profit_factor": pf, "first_half_pct": h1, "second_half_pct": h2, "max_drawdown_pct": dd}


def test_clear_winner_is_added_and_logged():
    c = {"id": "S120801", "name": "new", "status": "candidate", "added": "2026-12-08", "family": "breakout", "check_every": 5, "set": {}}
    past = {"A": _res(-30, pf=0.6), "B": _res(-20, pf=0.7), "S120801": _res(12)}
    doc, ch = manage.decide({**_doc(), "_candidates": [c]}, past, None, "2026-12-08")
    new = [s for s in doc["strategies"] if s["id"] == "S120801"][0]
    assert new["status"] == "active" and ch[0]["action"] == "added" and "_candidates" not in doc


def test_one_half_wonder_is_not_added_but_best_idea_gets_a_trial():
    c = {"id": "S120801", "name": "lucky", "status": "candidate", "added": "2026-12-08", "family": "breakout", "check_every": 5, "set": {}}
    past = {"A": _res(-30, pf=0.6), "S120801": _res(5, h1=20, h2=-12, pf=1.3)}
    doc, ch = manage.decide({**_doc(), "_candidates": [c]}, past, None, "2026-12-08")
    assert [x["reason"] for x in ch][0].startswith("one of today's best new ideas")   # beat A by 35 points: live trial
    past["S120801"] = _res(-28, pf=0.7)                                        # only 2 points better: no trial
    doc, ch = manage.decide({**_doc(), "_candidates": [c]}, past, None, "2026-12-08")
    assert ch == [] and all(s["id"] != "S120801" for s in doc["strategies"])


def test_live_loser_is_retired_but_contest_rules_never_are():
    live = {"results": [{"id": "A", "return_pct": -20.0, "closed": 30}, {"id": "B", "return_pct": -10.0, "closed": 12}]}
    past = {"A": _res(-30, pf=0.5), "B": _res(-25, pf=0.7)}
    doc, ch = manage.decide(_doc(), past, live, "2026-12-08")
    assert ch == []                                              # B is beating A live: stays
    live["results"][1]["return_pct"] = -26.0
    doc, ch = manage.decide(_doc(), past, live, "2026-12-08")
    st = {s["id"]: s["status"] for s in doc["strategies"]}
    assert st == {"A": "active", "B": "retired"} and "contest rules" in ch[0]["reason"]
    live["results"][0]["return_pct"] = -60.0                      # even a huge loss never retires A
    doc, ch = manage.decide(_doc(), past, live, "2026-12-08")
    assert {s["id"]: s["status"] for s in doc["strategies"]}["A"] == "active"


def test_too_new_to_judge_is_kept():
    live = {"results": [{"id": "A", "return_pct": 0.0, "closed": 30}, {"id": "B", "return_pct": -10.0, "closed": 12}]}
    doc = _doc(); doc["strategies"][1]["added"] = "2026-12-06"
    _, ch = manage.decide(doc, {"A": _res(0), "B": _res(-20, pf=0.5)}, live, "2026-12-08")
    assert ch == []


def test_lab_never_grows_past_its_limit():
    many = [{"id": f"X{i}", "name": f"x{i}", "status": "active", "added": "2026-12-01", "family": "breakout", "check_every": 15, "set": {}}
            for i in range(manage.MAX_ACTIVE - 2)]
    cands = [{"id": f"S12080{i}", "name": "c", "status": "candidate", "added": "2026-12-08", "family": "breakout", "check_every": 5, "set": {}} for i in range(3)]
    past = {"A": _res(-30, pf=0.6), **{c["id"]: _res(10 + i) for i, c in enumerate(cands)}}
    doc, ch = manage.decide({**_doc(*many), "_candidates": cands}, past, None, "2026-12-08")
    assert len([s for s in doc["strategies"] if s["status"] == "active"]) == manage.MAX_ACTIVE
    assert sum(c["action"] == "added" for c in ch) == 3 and sum(c["action"] == "retired" for c in ch) == 3


def test_new_ideas_run_through_the_past_test(market):
    cands = manage.make_candidates("2026-12-08", set(), n=6)
    out = backtest.run_backtest(market, P, variants=cands)
    assert {r["id"] for r in out["results"]} == {c["id"] for c in cands}


# ---------- live lab follows the strategy file
def test_live_lab_adds_and_retires_from_the_file(tmp_path, monkeypatch):
    from bot.lab import live
    sp = tmp_path / "strategies.json"
    two = {"strategies": [{"id": "A", "name": "Current bot", "family": "breakout", "check_every": 15, "set": {}, "status": "active"},
                          {"id": "Z", "name": "zed", "family": "vol_spike", "check_every": 5, "set": {}, "status": "active"}]}
    sp.write_text(json.dumps(two))
    lab = live.Lab(tmp_path / "live", sp)
    assert set(lab.books) == {"A", "Z"}
    two["strategies"][1]["status"] = "retired"
    sp.write_text(json.dumps(two))
    lab.reload(T0, {})
    assert set(lab.books) == {"A"} and lab.retired["Z"]["name"] == "zed" and lab.retired["Z"]["value"] == variants_house()["start_cash"]
    sp.write_text("{half written")
    lab.reload(T0, {})
    assert set(lab.books) == {"A"}                               # a bad file never retires everything
    lab.save([])
    again = live.Lab(tmp_path / "live", sp)
    assert "Z" in again.retired and set(again.books) == {"A"}
    s = again.summary({}, T0 + timedelta(hours=1))
    assert [r["id"] for r in s["results"]] == ["A"] and s["retired"][0]["id"] == "Z"


def test_trial_skips_ideas_with_too_few_trades_and_has_a_daily_cap():
    mk = lambda i: {"id": f"S12080{i}", "name": f"c{i}", "status": "candidate", "added": "2026-12-08", "family": "breakout", "check_every": 5, "set": {}}
    cands = [mk(i) for i in range(4)]
    past = {"A": _res(-30, pf=0.6), "S120800": _res(9, closed=10, pf=1.4),       # best, but only 10 trades
            "S120801": _res(5, pf=1.1, h1=9, h2=-4), "S120802": _res(4, pf=1.05, h1=-1, h2=5),
            "S120803": _res(3, pf=1.02, h1=-1, h2=4)}
    doc, ch = manage.decide({**_doc(), "_candidates": cands}, past, None, "2026-12-08")
    assert [c["id"] for c in ch] == ["S120801", "S120802", "S120803"][:manage.EXPLORE_PER_DAY]
    many = [mk(i) for i in range(1, 9)]
    past.update({c["id"]: _res(2, pf=1.01, h1=-1, h2=3) for c in many[3:]})
    doc, ch = manage.decide({**_doc(), "_candidates": many}, past, None, "2026-12-08")
    assert len(ch) == manage.EXPLORE_PER_DAY


def test_lab_house_rules_are_looser_except_for_the_contest_rules():
    house = {"floor": 100.0, "daily_halt_pct": 0.25}
    a = params_for({"id": "A", "set": {}}, P, house)
    x = params_for({"id": "X", "set": {"position_pct": 0.5}}, P, house)
    assert a["floor"] == P["floor"] and a["daily_halt_pct"] == P["daily_halt_pct"]
    assert x["floor"] == 100 and x["daily_halt_pct"] == 0.25 and x["position_pct"] == 0.5
    assert x["vault_share"] == P["vault_share"] == 0.5                        # Brandon's vault rule always stays
    from bot.lab import variants
    h = variants.load()["house"]
    assert h["floor"] / h["start_cash"] < P["floor"] / P["start_cash"]          # looser, as a share of the account


def test_random_bet_sizes_never_exceed_the_account():
    for c in manage.make_candidates("2026-12-10", set(), n=200):
        s = c["set"]
        if "max_positions" in s:
            assert s["max_positions"] * s["position_pct"] <= 1.0001


def test_random_daily_trend_ideas_keep_their_multi_day_exits():
    """Panel 2026-12-09: the shared random exits used to overwrite daily-trend ideas' wide stops and 7-14 day holds."""
    seen = 0
    for c in manage.make_candidates("2026-12-10", set(), n=400):
        if c["family"] == "trend_daily" and not c["set"].get("side"):
            s = c["set"]
            assert s["time_stop_hours"] in (168, 240, 336) and s["stop_atr"] >= 4 and s["stop_max"] >= 0.12
            assert s["trail_atr"][0][1] >= 6
            seen += 1
    assert seen


def test_learned_exit_versions_follow_the_exit_report():
    act = [{"id": "A", "name": "Current bot", "family": "breakout", "check_every": 15, "set": {}},
           {"id": "B", "name": "Five", "family": "breakout", "check_every": 5, "set": {"vol_mult": 2.5}},
           {"id": "C", "name": "Quiet", "family": "breakout", "check_every": 5, "set": {}}]
    past = {"A": {"return_pct": -30, "exits": {"judged": 40, "too_early_pct": 50.0, "good_pct": 30.0, "avg_missed_when_early_pct": 9.0}},
            "B": {"return_pct": -20, "exits": {"judged": 40, "too_early_pct": 20.0, "good_pct": 60.0}},
            "C": {"return_pct": -10, "exits": {"judged": 5, "too_early_pct": 90.0, "good_pct": 0.0}}}   # too few to judge
    out = manage.learned_exits(act, past, P, "2026-12-08", set())
    by = {o["parent"]: o for o in out}
    assert set(by) == {"A", "B"}
    loose, tight = by["A"]["set"], by["B"]["set"]
    assert loose["trail_atr"][0][1] == P["trail_atr"][0][1] + 1 and loose["time_stop_hours"] == P["time_stop_hours"] * 2
    assert tight["trail_atr"][0][1] == P["trail_atr"][0][1] - 1 and tight["vol_mult"] == 2.5
    assert by["A"]["name"] == "Current bot · looser exits" and by["A"]["origin"] == "learned"
    assert "50.0% were too early (missing 9.0% on those)" in by["A"]["about"]
    again = manage.learned_exits([{**by["A"], "status": "active"}], {by["A"]["id"]: past["A"]}, P, "2026-12-09", set())
    assert again[0]["name"] == "Current bot · looser exits"          # names don't pile up


def test_past_test_reports_exits(market):
    out = backtest.run_backtest(market, P)
    a = next(r for r in out["results"] if r["id"] == "A")
    assert "exits" in a and (a["exits"]["judged"] == 0 or 0 <= a["exits"]["too_early_pct"] <= 100)


def test_second_run_same_day_never_readds_a_copy():
    first = manage.make_candidates("2026-12-08", set())
    winner = {**first[4], "status": "active"}
    again = manage.make_candidates("2026-12-08", {winner["id"]}, known={manage.fingerprint(winner)})
    assert winner["id"] not in {c["id"] for c in again}
    assert manage.fingerprint(winner) not in {manage.fingerprint(c) for c in again}
    assert [c["id"] for c in again] == [c["id"] for c in first if c["id"] != winner["id"]]   # same ideas, same ids
    renamed = {**winner, "id": "ZZ", "name": "other name"}
    assert manage.fingerprint(renamed) == manage.fingerprint(winner)


def test_lab_starts_fresh_when_the_price_source_changes(tmp_path):
    from bot.lab import live
    d = tmp_path / "live"
    lab = live.Lab(d)
    lab.books["A"].cash = 123.0
    lab.save([{"strategy": "A", "ts": "2026-12-07T20:00:00+00:00", "symbol": "DOGE/USD", "side": "buy", "price": 1, "dollars": 200}])
    raw = json.loads((d / "books.json").read_text())
    raw["data"] = "alpaca"
    (d / "books.json").write_text(json.dumps(raw))
    fresh = live.Lab(d)
    assert fresh.books["A"].cash == 500 and not (d / "trades.csv").exists()
    arch = [p for p in d.iterdir() if p.name.startswith("archive-alpaca-")]
    assert len(arch) == 1 and (arch[0] / "trades.csv").exists()
    fresh.save([])
    assert live.Lab(d).books["A"].cash == 500                  # same source again: books kept


# ---------- new entry ideas
def _bars(closes, vols=None, opens=None):
    vols = vols or [100] * len(closes)
    out = []
    for i, c in enumerate(closes):
        o = opens[i] if opens else (closes[i - 1] if i else c)
        out.append({"t": engine.iso(T0 + timedelta(minutes=15 * i)), "o": o, "h": max(o, c) * 1.001, "l": min(o, c) * 0.999, "c": c, "v": vols[i]})
    return out


def test_momentum_fires_on_a_strong_run_only():
    flat = [1.0] * 25
    run = flat + [1.01, 1.025, 1.04]
    m = {"b15": _bars(run, [100] * 27 + [300]), "frac": 1.0, "trend": False, "btc_4h": 0.0}
    p = {**P, "mom_bars": 3, "mom_pct": 0.03, "mom_vol": 2.0}
    assert signals.momentum(m, p) is not None
    assert signals.momentum({**m, "b15": _bars(run, [100] * 28)}, p) is None                 # no volume
    assert signals.momentum({**m, "b15": _bars(flat + [1.01, 1.012, 1.015], [100] * 27 + [300])}, p) is None


def test_drop_bounce_needs_a_drop_then_an_up_candle():
    drop = [1.0] * 22 + [0.97, 0.94, 0.92]
    m = {"b15": _bars(drop + [0.935], [100] * 25 + [250]), "frac": 1.0, "trend": False, "btc_4h": -0.05}
    p = {**P, "drop_bars": 4, "drop_pct": 0.06, "bounce_vol": 2.0}
    assert signals.drop_bounce(m, p) is not None                                              # ignores Bitcoin by default
    assert signals.drop_bounce({**m, "b15": _bars(drop + [0.91], [100] * 25 + [250])}, p) is None     # still falling
    assert signals.drop_bounce({**m, "b15": _bars([1.0] * 25 + [1.01], [100] * 25 + [250])}, p) is None  # no drop


def test_random_control_is_repeatable_and_about_the_right_rate():
    hits = 0
    for i in range(4000):
        m = {"b15": [{"t": f"2026-12-07T{i:05d}", "c": 1}], "frac": 1.0, "symbol": "DOGE/USD"}
        a = signals.random_entry(m, {"rand_pct": 0.05})
        assert a == signals.random_entry(dict(m), {"rand_pct": 0.05})
        hits += a is not None
    assert 120 < hits < 280


def test_dip_and_cross_can_ignore_the_trend_when_told():
    b = _bars([1.0 - 0.004 * i for i in range(25)] + [0.905])
    m = {"b15": b, "frac": 1.0, "trend": False, "btc_4h": 0.0}
    assert signals.rsi_dip(m, P) is None
    assert signals.rsi_dip(m, {**P, "use_trend": False}) is not None


# ---------- limit-order buys
def _mkt(bid=1.0, ask=1.001, base=None, atr=0.02):
    return {"DOGE/USD": {"bid": bid, "ask": ask, "atr": atr, "trend": True, "frac": 1.0,
                         "b15": [{"t": engine.iso(T0), "o": 1, "h": 1, "l": 1, "c": 1, "v": 1}], "base": base or []}}


def _c(minute, low, high=1.01):
    return {"t": engine.iso(T0 + timedelta(minutes=minute)), "o": 1.0, "h": high, "l": low, "c": 1.0, "v": 1}


LIM = {"id": "X", "family": "random", "check_every": 1, "set": {}}


def _p(**kw):
    return {**P, "rand_pct": 1.0, "entry_order": "limit", "limit_wait_min": 15, **kw}


def test_limit_buy_waits_then_fills_at_its_price_with_the_lower_fee():
    led, pend, p = engine.fresh_book(P), {}, _p()
    now = T0 + timedelta(minutes=1)
    assert engine.step(led, LIM, p, now, _mkt(base=[_c(0, 0.99)]), 0.0, True, None, pend) == []
    assert "DOGE/USD" in pend and not led.positions and pend["DOGE/USD"]["limit"] == 1.0
    t = engine.step(led, LIM, p, now + timedelta(minutes=1), _mkt(base=[_c(0, 0.99), _c(1, 0.995)]), 0.0, False, None, pend)
    assert t[0]["price"] == 1.0 and t[0]["order"] == "limit" and not pend
    pos = led.positions["DOGE/USD"]
    assert pos["qty"] == pytest.approx(t[0]["dollars"] * (1 - engine.MAKER_FEE) / 1.0)
    market = engine.fresh_book(P)
    m = engine.step(market, {**LIM}, {**P, "rand_pct": 1.0}, now, _mkt(), 0.0, True, None, {})
    assert m[0]["price"] > t[0]["price"]                      # a market buy pays the ask plus slippage


def test_limit_buy_needs_a_trade_below_and_expires():
    led, pend, p = engine.fresh_book(P), {}, _p()
    now = T0 + timedelta(minutes=1)
    engine.step(led, LIM, p, now, _mkt(base=[_c(0, 0.99)]), 0.0, True, None, pend)
    engine.step(led, LIM, p, now + timedelta(minutes=1), _mkt(base=[_c(1, 1.0)]), 0.0, False, None, pend)
    assert "DOGE/USD" in pend and not led.positions               # only touched the price: not filled
    engine.step(led, LIM, p, now + timedelta(minutes=16), _mkt(base=[_c(15, 1.0)]), 0.0, False, None, pend)
    assert not pend and not led.positions                          # time ran out: cancelled
    assert led.cash == 500


def test_limit_buys_hold_their_slot_and_money():
    led, pend = engine.fresh_book(P), {}
    p = _p(max_positions=1)
    mk = {**_mkt(), "PEPE/USD": _mkt()["DOGE/USD"]}
    engine.step(led, LIM, p, T0 + timedelta(minutes=1), mk, 0.0, True, None, pend)
    assert len(pend) == 1                                         # one slot, already taken by the waiting order


def test_limit_strategies_run_in_the_past_test(market):
    v = [{"id": "LIM", "name": "lim", "family": "breakout", "check_every": 15, "set": {"entry_order": "limit", "use_trend": False, "vol_mult": 1.2}},
         {"id": "MKT", "name": "mkt", "family": "breakout", "check_every": 15, "set": {"use_trend": False, "vol_mult": 1.2}}]
    out = backtest.run_backtest(market, P, variants=v)
    lim = [t for t in out["trades"]["LIM"] if t["side"] == "buy"]
    mkt = [t for t in out["trades"]["MKT"] if t["side"] == "buy"]
    assert mkt and all(t.get("order") == "limit" for t in lim)
    assert len(lim) <= len(mkt) + 2                               # some limit buys never fill


def test_learned_entry_versions_follow_buy_timing():
    act = [{"id": "A", "name": "Current bot", "family": "breakout", "check_every": 15, "set": {}},
           {"id": "B", "name": "Lim", "family": "breakout", "check_every": 5, "set": {"entry_order": "limit", "limit_offset": 0.005, "limit_wait_min": 30}},
           {"id": "C", "name": "Good", "family": "breakout", "check_every": 5, "set": {"entry_order": "limit"}}]
    e = lambda g, l, w: {"judged": 40, "good_pct": g, "late_pct": l, "wait_pct": w}
    past = {"A": {"return_pct": -5, "entries": e(30, 40, 20)}, "B": {"return_pct": -8, "entries": e(35, 10, 50)},
            "C": {"return_pct": -9, "entries": e(70, 10, 10)}}
    by = {o["parent"]: o for o in manage.learned_entries(act, past, P, "2026-12-08", set())}
    assert by["A"]["set"] == {"entry_order": "limit", "limit_offset": 0.01, "limit_wait_min": 60}   # late-heavy: deeper
    assert by["B"]["set"]["limit_offset"] == 0.01 and by["B"]["set"]["limit_wait_min"] == 60
    assert by["C"]["set"] == {} and by["C"]["name"] == "Good · quicker buys"
    assert len({o["id"] for o in by.values()}) == 3 and all(o["id"].startswith("E1208") for o in by.values())


def test_past_test_reports_buy_timing(market):
    a = next(r for r in backtest.run_backtest(market, P)["results"] if r["id"] == "A")
    assert a["entries"]["judged"] > 0 and abs(sum(a["entries"][k] for k in ("good_pct", "late_pct", "wait_pct", "flat_pct")) - 100) < 0.5


def test_trial_needs_a_profit_not_just_beating_the_contest_rules():
    mk = lambda i: {"id": f"S12090{i}", "name": f"c{i}", "status": "candidate", "added": "2026-12-09", "family": "breakout", "check_every": 5, "set": {}}
    past = {"A": _res(-30, pf=0.6), "S120901": _res(-12, pf=0.85, h1=6, h2=-18),    # 18 points better than A, still lost
            "S120902": _res(1, pf=0.95, h1=3, h2=-2)}                                # made money, but lost more than it won
    _, ch = manage.decide({**_doc(), "_candidates": [mk(1), mk(2)]}, past, None, "2026-12-09")
    assert ch == []
    past["S120902"] = _res(1, pf=1.0, h1=3, h2=-2)
    _, ch = manage.decide({**_doc(), "_candidates": [mk(1), mk(2)]}, past, None, "2026-12-09")
    assert [c["id"] for c in ch] == ["S120902"]


def test_versions_learned_on_the_same_days_must_also_win_the_last_30_days():
    c = {"id": "N120901", "name": "sweep", "status": "candidate", "added": "2026-12-09", "family": "breakout",
         "check_every": 5, "set": {}, "origin": "sweep", "parent": "B"}
    past = {"A": _res(-30, pf=0.6), "N120901": {**_res(12), "check": {"n": 14, "pnl": -3.0, "pf": 0.8}}}
    _, ch = manage.decide({**_doc(), "_candidates": [c]}, past, None, "2026-12-09")
    assert ch == []                                                   # great 90 days, lost on the last 30
    past["N120901"]["check"] = {"n": 6, "pnl": 20.0, "pf": 3.0}         # too few trades there
    assert manage.decide({**_doc(), "_candidates": [c]}, past, None, "2026-12-09")[1] == []
    past["N120901"]["check"] = {"n": 12, "pnl": 9.0, "pf": 1.3}
    _, ch = manage.decide({**_doc(), "_candidates": [c]}, past, None, "2026-12-09")
    assert [x["id"] for x in ch] == ["N120901"] and "last 30 days on its own" in ch[0]["reason"]
    rnd = {**c, "id": "S120901", "origin": "search"}                   # random new ideas aren't learned: old rule only
    past["S120901"] = {**_res(12), "check": {"n": 3, "pnl": -1.0, "pf": 0.5}}
    _, ch = manage.decide({**_doc(), "_candidates": [rnd]}, past, None, "2026-12-09")
    assert [x["id"] for x in ch] == ["S120901"]


def test_backtest_reports_the_unseen_last_30_days(market):
    from bot.lab import sessions
    out = backtest.run_backtest(market, P)
    cut = engine.parse(out["to"]) - timedelta(days=backtest.CHECK_DAYS)
    for r in out["results"]:
        assert r["check"] == sessions.check_stats(out["trades"][r["id"]], cut)
        assert r["check"]["n"] <= r["closed"]


def variants_house():
    from bot.lab import variants
    return {**{"start_cash": 500}, **variants.load().get("house", {})}
