"""The 2-year check: does a strategy still work outside the last 90 days?

    python -m bot.lab.longcheck --days 730 --top 12

Why (2026-12-08): the daily job tests 90 days, which can be one kind of market (the last 90 days were a crypto
sell-off). Grok's lab tests 3 years and found that most strategies that look good on a few months don't hold up.
No strategy goes to the contest bot before it passes this check (docs/lab.md).

What it does: replays the contest rules (A), the random controls (Y, Z, and SR for shorts) and the daily job's best strategies on
2 years of 15-minute Coinbase candles with the same engine, fees and slippage as the daily job (5-minute strategies
look every 15 minutes here). Market context (funding, Fear & Greed, daily trends, stock market) covers the 2 years
too. Then it splits the 2 years into four 6-month periods: a strategy "holds up" only if it made money in at least
3 of the 4, has a profit factor of 1.1+ overall and 50+ closed trades.

Honest limits: today's coin list (coins that died earlier aren't in it, which flatters buying); 15-minute steps.
The last 6-month period contains the 90-day test the strategies were picked on, so only periods 1-3 are truly unseen
(shown separately; the holds-up rule itself is Brandon's and unchanged). Strategies that differ only in their exits are
one entry idea: only the best of them takes a slot. Uses the committed Coinbase contract list (the daily job refreshes
it), so a run never changes files outside lab/longcheck.
Writes lab/longcheck/results.json and lab/longcheck/README.md. Runs weekly on GitHub (workflow "lab long check").
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot.data import market_data
from bot.lab.backtest import WARMUP_DAYS, fetch_history, run_parallel
from bot.lab.engine import iso, parse
from bot.lab.manage import _rounded
from bot.lab.variants import load
from bot.lab import hedge, regime, scorecard

ROOT = Path(__file__).resolve().parent.parent.parent
PERIODS = 4
CONTROLS = ("A", "Y", "Z", "SR")     # SR (random shorts) added 2026-12-10: the yardstick for the many short strategies
COST_WARN = 0.003            # per side: above this, short-term trades on the coin rarely pay (listed, never dropped)
# settings that only change how a trade ends or how big it is: strategies differing only in these share one entry idea
EXIT_KEYS = {"stop_atr", "stop_min", "stop_max", "trail_start_r", "trail_atr", "time_stop_hours", "time_stop_min_gain",
             "take_profit_r", "fee", "slippage", "funding_per_hour", "venue", "position_pct", "max_positions",
             "cooldown_hours_after_loss", "record_features", "breakeven_r", "breakeven_lock", "fixed_stop"}
# The slow exit (idea P12100101, frozen 2026-12-10 before any result): the same entries held 48 hours with a fixed 8%
# stop, no trailing stop, no target and no breakeven (time_stop_min_gain 9.99: always closes at 48 h). Half the size per
# trade and twice the slots, so the money at risk matches a 4% stop. One setting only: no sweep before the verdict.
H48 = {"stop_atr": 0.0, "stop_min": 0.08, "stop_max": 0.08, "fixed_stop": True, "trail_start_r": 99,
       "take_profit_r": None, "breakeven_r": None, "time_stop_hours": 48, "time_stop_min_gain": 9.99}
NO_HISTORY = {"oi_chg", "oi_2h", "oi_24h"}     # open interest: no 2-year history here (Coinalyze key is daily-job only)


def entry_key(s):
    """The entry idea: family + entry settings (incl. side, hours, market moods, conditions), not exits or names.
    5- and 15-minute versions count as one, since this check looks every 15 minutes anyway."""
    return json.dumps([s.get("family"), _rounded({k: v for k, v in (s.get("set") or {}).items() if k not in EXIT_KEYS})],
                      sort_keys=True)


def unjudgeable(s):
    """Why this check can't judge a strategy (None if it can): it looks every minute, follows live-only trader
    feeds, or needs open-interest history."""
    st = s.get("set") or {}
    if s.get("check_every") not in (5, 15):
        return "looks every minute (live lab only)"
    if s.get("family") == "smart_money":
        return "follows top traders' live trades (no history)"
    if any(c[0] in NO_HISTORY for c in (st.get("conds") or []) + (st.get("when") or [])):
        return "needs open-interest history"
    return None


def kept_from(prev):
    """Panel G6 (2026-12-11): the strategies the previous run found holding up, rescued or with a real entry edge (the
    deep check's finalists) stay in the next run, even when their 90-day result drops them from the top. Chart, exit
    and rescue versions (BE1@4h, X~exit) keep their base strategy (BE1, X), which brings the versions back."""
    ids = [r["id"] for r in prev.get("results", []) if r.get("holds_up")]
    ids += [x.get("parent") or x["id"] for x in prev.get("rescue", []) if x.get("rescued")]
    ids += [e["id"] for e in prev.get("edge_check", []) if "the entry adds" in e.get("verdict", "")]
    return list(dict.fromkeys(i.split("@")[0].split("~")[0] for i in ids if i))


def pick(doc, results, top, keep=()):
    """The contest rules, the random controls, strategies marked "long_check": true (rare-trade ideas the 90 days
    can't judge, tested here whatever their 90-day result) and the daily job's best active strategies: one per entry
    idea (the best 90-day one), up to `top`. Returns (strategies to test, [(strategy, why it can't be checked)])."""
    act = {s["id"]: s for s in doc["strategies"] if s.get("status", "active") == "active"}
    skipped = [(s, unjudgeable(s)) for s in act.values() if unjudgeable(s)]
    forced = [i for i, s in act.items() if s.get("long_check") and i not in CONTROLS and not unjudgeable(s)]
    forced += [i for i in keep if i in act and i not in forced and i not in CONTROLS and not unjudgeable(act[i])]
    seen, ids = {entry_key(act[i]) for i in forced}, []
    for r in sorted(results, key=lambda r: -r.get("return_pct", -999)):
        s = act.get(r["id"])
        if s is None or r["id"] in CONTROLS or r.get("closed", 0) < 20 or len(ids) == top or unjudgeable(s):
            continue
        k = entry_key(s)
        if k in seen:
            continue
        seen.add(k)
        ids.append(r["id"])
    return [act[i] for i in [i for i in CONTROLS if i in act] + forced + ids], skipped


def costly(symbols):
    """Coins whose Coinbase futures cost per side (fee + per-contract fee + slippage, at the saved price) is above
    COST_WARN: {coin: cost %}."""
    from bot.lab import venue
    out = {}
    for s in symbols:
        if venue.listed(s):
            c = venue.cost(s)
            if c["fee"] + c["slippage"] > COST_WARN:
                out[s] = round((c["fee"] + c["slippage"]) * 100, 3)
    return out


def code_commit():
    sha = os.environ.get("GITHUB_SHA")
    if sha:
        return sha[:12]
    try:
        return subprocess.run(["git", "rev-parse", "--short=12", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                              timeout=10).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def overlaps(per, window):
    """Per period: does it overlap the 90-day test (window = (from, to) ISO strings, or None)?"""
    if not window or not all(window):
        return [False] * len(per)
    a, z = window
    return [c["from"] < z and c["to"] > a for c in per]


def slice_bars(bars, start, end):
    """Candles from start (incl.) to end (excl.)."""
    a, z = iso(start), iso(end)
    return {s: [x for x in v if a <= x["t"] < z] for s, v in bars.items()}


def pooled(rows):
    """Profit factor and trade count over all periods together."""
    won = sum(t["pnl"] for r in rows for t in r if t.get("side") in ("sell", "cover") and (t.get("pnl") or 0) > 0)
    lost = -sum(t["pnl"] for r in rows for t in r if t.get("side") in ("sell", "cover") and (t.get("pnl") or 0) < 0)
    n = sum(1 for r in rows for t in r if t.get("side") in ("sell", "cover") and t.get("pnl") is not None)
    return (round(won / lost, 2) if lost else None), n


SAT_OUT = 5          # a period with fewer trades than this was sat out (e.g. a strategy for one kind of market)
MIN_TRADES = 50      # over the whole 2 years; fewer = too few to judge yet (not a fail)


def verdict(per, pf, closed):
    """Fair to strategies built for one kind of market (Brandon, 2026-12-09): periods it sat out (under 5 trades)
    don't count against it. Among the periods it traded: profit in all but at most one, and at least 2 of them;
    profit factor 1.1+ over the 2 years; 50+ trades (fewer: "too few trades to judge yet", not a fail)."""
    active = [c for c in per if c.get("n", SAT_OUT) >= SAT_OUT]
    good = sum(1 for c in active if c["return_pct"] > 0)
    judged = closed >= MIN_TRADES
    ok = judged and len(active) >= 2 and good >= len(active) - 1 and (pf or 0) >= 1.1
    return {"periods_profitable": good, "periods_active": len(active), "judged": judged, "holds_up": ok,
            "status": "holds up" if ok else ("too few trades to judge yet" if not judged else "fails")}


def in_sample(per, chosen):
    """Marks each period that overlaps the data the strategy was picked on (its "chosen_on" window) and returns the
    periods left to judge it on (Brandon/panel G1, 2026-12-11)."""
    if not chosen or not chosen.get("from") or not chosen.get("to"):
        return per
    a, z = chosen["from"], _end(chosen["to"])
    for c in per:
        c["in_sample"] = c["from"] < z and c["to"] > a
    return [c for c in per if not c["in_sample"]]


def _end(to):
    """A chosen_on "to" as a comparable end: a day (YYYY-MM-DD) means its last second; a full time stays as it is."""
    return to if "T" in to else to + "T23:59:59Z"


def widen(chosen, a, z, by):
    """chosen_on covering both `chosen` (or None) and the window a..z (rescues: the parent's window plus the period
    the fix was picked on)."""
    if not chosen or not chosen.get("from") or not chosen.get("to"):
        return {"by": by, "from": a, "to": z}
    return {"by": f"{chosen.get('by')} + {by}", "from": min(chosen["from"], a), "to": max(chosen["to"], z, key=_end)}


def backfill_chosen_on(doc, runs=()):
    """One-off, idempotent (panel 2026-12-12): rescues that joined before rescue fixes carried "chosen_on" (active RS
    strategies) had their fix picked on periods 1-2 of the 2-year run that rescued them. Sets chosen_on to those two
    periods: from a run in `runs` (2-year results.json docs from days before it joined) whose rescue list has it, else
    estimated from the day it joined (that run ended on it or the day before: joined - 731 days to joined - 365 days).
    Chart-size joins ("with one fix (4-hour chart)") were picked on all four periods: left as they are, listed for the
    chair. Skips any strategy whose chosen_on already names a rescue fix. Returns [(id, chosen_on or None, how)]."""
    import re
    from datetime import date
    out = []
    for s in doc.get("strategies", []):
        if s.get("status", "active") != "active" or not s["id"].startswith("RS") or s.get("origin") != "rescue":
            continue
        if "rescue" in ((s.get("chosen_on") or {}).get("by") or ""):
            continue
        if re.search(r"\(\d+-hour chart\)", s.get("about", "")):
            out.append((s["id"], None, "chart-size join (held up on all 4 periods): not set"))
            continue
        found = None
        for r in sorted(runs, key=lambda r: r.get("at") or ""):
            if (r.get("at") or "9")[:10] >= s.get("added", ""):
                continue
            for x in r.get("rescue", []):
                if x.get("rescued") and (x.get("strategy") or {}).get("name") == s["name"] and len(x.get("periods") or []) >= 2:
                    found = (r, x)
        if found:
            per = found[1]["periods"]
            a, z, how = per[0]["from"], per[1]["to"], f"periods 1-2 of the 2-year run of {found[0]['at']}"
        else:
            d = date.fromisoformat(s["added"])
            a, z = (d - timedelta(days=731)).isoformat(), (d - timedelta(days=365)).isoformat()
            how = f"estimated from the day it joined ({s['added']})"
        s["chosen_on"] = widen(s.get("chosen_on"), a, z, "2-year rescue fix, periods 1-2 (backfilled 2026-12-12)")
        out.append((s["id"], s["chosen_on"], how))
    return out


def without_best(per):
    """Panel G2 (2026-12-11): the average 6-month return over the unseen periods it traded in, with its single best one
    removed; with fewer than 2 such periods, over all the periods it traded in, best removed. None if under 2."""
    act = [c for c in per if c.get("n", SAT_OUT) >= SAT_OUT]
    pool = [c for c in act if not c.get("overlaps_90d")]
    if len(pool) < 2:
        pool = act
    if len(pool) < 2:
        return None
    xs = sorted(c["return_pct"] for c in pool)[:-1]
    return round(sum(xs) / len(xs), 1)


def holds(per, pf, closed, chosen=None):
    """The full rule: verdict() AND, over the periods that don't overlap the 90-day test the strategy was picked on
    (and that it traded in): profit in all but one and a profit on average (two tiny wins and one big loss don't
    pass), so a strategy can't pass just by fitting the recent market (Claude's decision 2026-12-09); AND still a
    profit on average with its single best period removed (panel G2, 2026-12-11: one +149% half-year carried BE1@4h).
    chosen: the strategy's "chosen_on" window; periods inside it are left out (G1); under 2 left: forward test only."""
    judged = in_sample(per, chosen)
    v, u = verdict(judged, pf, closed), unseen(judged)
    v["best_removed_avg_pct"] = without_best(judged)
    v["in_sample_periods"] = len(per) - len(judged)
    if len(judged) < 2:
        v.update(holds_up=False, status="in-sample: forward test only")
    elif v["holds_up"]:
        if u["unseen_periods"] == 0:
            v.update(holds_up=False, status="only traded in the period it was picked on")
        elif not (u["unseen_profitable"] >= max(1, u["unseen_periods"] - 1) and (u["unseen_avg_pct"] or 0) > 0):
            v.update(holds_up=False, status="fails on the periods it wasn't picked on")
        elif (v["best_removed_avg_pct"] or 0) <= 0:
            v.update(holds_up=False, status="loses without its best period")
    return {**v, **u}


def unseen(per):
    """Only the periods that don't overlap the 90-day test and that the strategy traded in."""
    rest = [c for c in per if not c.get("overlaps_90d") and c.get("n", SAT_OUT) >= SAT_OUT]
    if not rest:
        return {"unseen_periods": 0, "unseen_avg_pct": None, "unseen_profitable": 0}
    return {"unseen_periods": len(rest), "unseen_avg_pct": round(sum(c["return_pct"] for c in rest) / len(rest), 1),
            "unseen_profitable": sum(1 for c in rest if c["return_pct"] > 0)}


# ---------- every chart size, and on how many coins (Brandon, 2026-12-09): a strategy may only work on 15-minute
# candles, or only on 1-hour or 4-hour ones, but on many coins. Each chart size is judged as its own strategy; working
# on many coins is evidence, since one coin can be luck.
def chart_versions(variants):
    from bot.lab.manage import NO_CHART
    out = []
    for v in variants:
        if v["id"] in CONTROLS or v.get("family") in NO_CHART or v.get("set", {}).get("chart", 15) != 15:
            continue
        for ch, label in ((60, "1-hour"), (240, "4-hour")):
            out.append({**v, "id": f"{v['id']}@{label[0]}h", "name": f"{v['name']} · {label} chart", "chart_of": v["id"],
                        "set": {**v.get("set", {}), "chart": ch}})
    return out


def slow_exit_versions(variants, base_p):
    """One '<ID>~H48' version per entry idea (skipping chart versions and A/Z), with the H48 exit. The random controls
    Y and SR get one too: random entries held 48 h are the yardstick."""
    from bot.lab.variants import params_for
    out, seen = [], set()
    for v in variants:
        if v.get("chart_of") or v["id"] in ("A", "Z") or v.get("check_every") not in (5, 15):
            continue
        k = entry_key(v)
        if k in seen:
            continue
        seen.add(k)
        p = params_for(v, base_p)
        out.append({**v, "id": f"{v['id']}~H48", "name": f"{v['name']} · held 48 h, fixed 8% stop", "slow_of": v["id"],
                    "set": {**v.get("set", {}), **H48, "position_pct": round(p["position_pct"] / 2, 4),
                            "max_positions": int(p["max_positions"]) * 2}})
    return out


def slow_exit_table(variants, per_res, mask):
    """Per entry idea: its own exits vs H48, per trade, over all periods and the unseen ones (mask), next to random
    entries of the same side held the same way."""
    def pt(vid, m=None):
        return per_trade([t for k, pr in enumerate(per_res) if m is None or m[k] for t in pr["trades"].get(vid, [])])

    def n(vid):
        return sum(1 for pr in per_res for t in pr["trades"].get(vid, []) if t.get("side") in ("sell", "cover"))

    def per_period(vid):
        return [per_trade(pr["trades"].get(vid, [])) for pr in per_res]
    out = []
    for v in variants:
        if not v.get("slow_of"):
            continue
        rid = "SR~H48" if v.get("set", {}).get("side") == "short" else "Y~H48"
        own_id = v["slow_of"]
        out.append({"id": own_id, "name": v["name"], "side": v.get("set", {}).get("side", "long"), "random_id": rid,
                    "own": pt(own_id), "own_unseen": pt(own_id, mask), "h48": pt(v["id"]), "h48_unseen": pt(v["id"], mask),
                    "trades": n(v["id"]), "random": pt(rid), "random_unseen": pt(rid, mask),
                    "h48_periods": per_period(v["id"]), "random_periods": per_period(rid)})
        out[-1]["real"] = slow_entry_real(out[-1])
    return out


SLOW_EDGE = 0.2      # % a trade over random entries held the same way, in every period (P12100101 rule (c))


def slow_entry_real(row):
    """P12100101 rule (c), frozen 2026-12-10: the H48 version beats random entries of the same side held the same way
    by SLOW_EDGE+ a trade in every period."""
    if row.get("id") in CONTROLS:
        return False
    pairs = list(zip(row.get("h48_periods") or [], row.get("random_periods") or []))
    return bool(pairs) and all(a is not None and b is not None and a - b >= SLOW_EDGE for a, b in pairs)


def coins_won(trade_lists, min_trades=3):
    """(coins it made money on, coins it traded min_trades+ times) over all periods."""
    by = {}
    for trs in trade_lists:
        for t in trs:
            if t.get("side") in ("sell", "cover") and t.get("pnl") is not None:
                n, pnl = by.get(t["symbol"], (0, 0.0))
                by[t["symbol"]] = (n + 1, pnl + t["pnl"])
    traded = [pnl for n, pnl in by.values() if n >= min_trades]
    return sum(1 for x in traded if x > 0), len(traded)


# ---------- is it the entry, or just the exit and the market? (Brandon, 2026-12-09: "let's find winning strategies")
# A strategy that passes is re-run next to twins with the same coins, side and exit: random entries at about the same
# rate, and (for a time-of-day rule) the same rule at other hours. If the twins make money too, the profit comes from
# the exit or from the market's direction, not from the entry, and it is not an edge we understand.
TWIN_HOURS = (3, 7, 14, 16, 20)
EDGE_MARGIN = 0.2            # % per trade the entry must add over random entries with the same exit


STEP_MIN = 15                # the 2-year and deep checks step every 15 minutes: 5-minute strategies look every 15 too
TWIN_MIN = 20                # a period/year whose random twin closed fewer trades isn't judged for "beats random"


def coin_days(bars, start, end):
    """{coin: set of UTC days with a candle in [start, end)}: when the engine can look at each coin."""
    a, z = iso(start), iso(end)
    return {s: {x["t"][:10] for x in v if a <= x["t"] < z} for s, v in bars.items()}


def tradable(s, symbols, base_p=None):
    """The coins this strategy can trade (engine.step): its own coin list, and only coins with a Coinbase perpetual
    when its venue is cb_futures (the house venue)."""
    from bot.lab import venue
    from bot.lab.variants import params_for
    p = params_for(s, base_p or {})
    return [c for c in symbols if (not p.get("coins") or c in p["coins"])
            and (p.get("venue") != "cb_futures" or venue.listed(c))]


def twin_looks(s, days_by_coin, states=None, base_p=None, samples=None):
    """How many times the engine lets this strategy look for an entry: one look per tradable coin per 15-minute step
    on days the coin has candles, only on days in its market states ("states") and in its trading hours, and (with
    samples from gate_samples()) only the share of those looks where its "when" condition and market moods ("regime")
    let it trade (panel 2026-12-12: W121103's twin made 103 trades to its 247). Not counted: the family's own gates."""
    from bot.lab.sessions import SESSIONS
    st = s.get("set") or {}
    ok = None if not st.get("states") else {d for d, x in (states or {}).items() if x in st["states"]}
    can = set(tradable(s, list(days_by_coin), base_p))
    days = sum(len(d if ok is None else d & ok) for c, d in days_by_coin.items() if c in can)
    hrs = st.get("hours")
    share = 1.0 if not hrs else sum(b - a for k, _, a, b in SESSIONS if k in hrs) / 24
    gate = 1.0 if samples is None else gate_share(s, samples, states, base_p)
    return days * 1440 / STEP_MIN * share * gate


GATE_SAMPLES = 20000         # looks sampled per chart size to measure how often a "when"/"regime" gate is open


def has_gate(s):
    """True when a "when" condition or market moods ("regime") switch the strategy's looks on and off."""
    st = s.get("set") or {}
    return bool(st.get("when") or st.get("regime"))


def gate_samples(bars, timeline, start, end, charts=(15,), n=GATE_SAMPLES):
    """What the engine sees at evenly spaced looks in [start, end) (about n per chart size): {chart: [(coin, moment,
    features, Bitcoin's mood)]}. Same inputs as engine.step: the coin's finished candles at that moment (on a 1-hour or
    4-hour chart: its finished candles plus the forming one, as chart_view builds them), Bitcoin's 4-hour change from
    finished candles, and the market context known then (timeline.ctx). Nothing from after the moment."""
    import bisect
    from bot.lab.backtest import Coin
    from bot.lab.context import regime as regime_of
    from bot.lab.moves import features
    step = timedelta(minutes=STEP_MIN)
    a, z = iso(start), iso(end)
    total = sum(1 for v in bars.values() for x in v if a <= x["t"] < z)
    every = max(1, total // max(n, 1))
    btc = bars.get("BTC/USD") or []
    bt, bc = [parse(x["t"]) for x in btc], [x["c"] for x in btc]
    moods, out = {}, {ch: [] for ch in charts}
    for sym, v in sorted(bars.items()):
        if not v:
            continue
        coin = Coin(v, step) if any(ch != 15 for ch in charts) else None      # bigger charts only
        for i in range(0, len(v), every):
            now = parse(v[i]["t"]) + step                   # candle i has just finished: the engine looks now
            if not (start <= now < end):
                continue
            if coin:
                coin.advance(now)
            j = bisect.bisect_right(bt, now - step) - 1     # Bitcoin's last finished candle
            b4 = bc[j] / bc[j - 16] - 1 if j >= 16 and bc[j - 16] else None
            ctx = timeline.ctx(sym, now) if timeline else None
            if now not in moods:
                moods[now] = regime_of(((timeline.ctx("BTC/USD", now) if timeline and btc else None) or {}).get("btc_regime"))
            for ch in charts:
                if ch == 15:                                # the last 60 finished candles, as the engine's window
                    w, frac = v[max(0, i - 59):i + 1], 1.0
                else:
                    w, frac = coin.chart(now, ch, 60)
                out[ch].append((sym, now, features(w, frac, b4, ctx) if w else None, moods[now]))
    return out


def gate_share(s, samples, states=None, base_p=None):
    """The share of this strategy's looks (tradable coins, its market states and hours) where its "when" condition and
    market moods let it trade, from gate_samples() (1.0 without a gate or without samples)."""
    from bot.lab.sessions import hours_ok
    st = s.get("set") or {}
    when, moods = st.get("when"), st.get("regime")
    if not when and not moods:
        return 1.0
    pool = samples.get(st.get("chart", 15)) or samples.get(15) or []
    can = set(tradable(s, sorted({x[0] for x in pool}), base_p))
    ok = None if not st.get("states") else {d for d, x in (states or {}).items() if x in st["states"]}
    seen = opened = 0
    for sym, now, f, mood in pool:
        if sym not in can or (ok is not None and now.strftime("%Y-%m-%d") not in ok) or not hours_ok(now, st.get("hours")):
            continue
        seen += 1
        if moods and mood not in moods:
            continue
        if when and not (f and all(f.get(k) is not None and lo <= f[k] < hi for k, lo, hi in when)):
            continue
        opened += 1
    return opened / seen if seen else 1.0


def twins(s, n_trades, n_coins=None, days=None, looks=None):
    """looks: from twin_looks() (how the engine actually steps); else days x 96 steps x coins (no venue/state gates)."""
    st = s.get("set", {})
    if looks is None:
        looks = days * 1440 / STEP_MIN * (len(st.get("coins") or []) or n_coins)
    out = [{**s, "id": f"{s['id']}~random", "name": f"{s['name']} · random entries", "family": "random",
            "twin_of": s["id"], "twin": "random entries, same exit",
            "set": {**st, "rand_pct": max(n_trades / max(looks, 1), 1e-5), "rand_seed": 7}}]
    if s.get("family") == "us_close_fade":
        out += [{**s, "id": f"{s['id']}~{h}h", "name": f"{s['name']} · at {h}:00 ET", "twin_of": s["id"],
                 "twin": f"same rule at {h}:00 ET", "set": {**st, "at_hour_et": h}}
                for h in TWIN_HOURS if h != st.get("at_hour_et")]
    return out


def closed_n(trs):
    """Closed trades with a result (what per_trade averages over)."""
    return sum(1 for t in trs if t.get("side") in ("sell", "cover") and t.get("pnl_pct") is not None)


def per_trade(trs):
    """Average result per closed trade, in % after costs (None if none)."""
    xs = [t["pnl_pct"] for t in trs if t.get("side") in ("sell", "cover") and t.get("pnl_pct") is not None]
    return round(sum(xs) / len(xs) * 100, 2) if xs else None


def edge_verdict(own, rand, own_per, rand_per, hours, rand_n=None, skip=None):
    """own/rand: per-trade % over the judged periods; own_per/rand_per: per period; hours: per-trade % of the other hours.
    rand_n: the random twin's closed trades per period (None: all judged); a period where the twin closed fewer than
    TWIN_MIN isn't judged for "beats random" (panel G3, 2026-12-11). skip: per period, True when it overlaps the 90-day
    test or the strategy's chosen_on window: not judged either, like holds() (panel 2026-12-12)."""
    if own is None or rand is None or (rand_n is not None and sum(rand_n) < TWIN_MIN):
        return "not enough trades to compare"
    sk = [bool(skip and k < len(skip) and skip[k]) for k in range(len(own_per))]
    few = [not sk[k] and rand_n is not None and not (k < len(rand_n) and rand_n[k] >= TWIN_MIN) for k in range(len(own_per))]
    ok = [not a and not b for a, b in zip(sk, few)]
    pairs = [(a, b) for (a, b), j in zip(zip(own_per, rand_per), ok) if j and a is not None and b is not None]
    beats, nj = sum(1 for a, b in pairs if a > b), len(pairs)
    why_not = ", ".join(x for x in ((f"{sum(sk)} in-sample or in the 90-day test" if any(sk) else ""),
                                    (f"{sum(few)} with under {TWIN_MIN} random trades" if any(few) else "")) if x)
    msg = []
    if own <= 0:
        msg.append(f"loses {own:+.2f}% a trade here (random entries with the same exit: {rand:+.2f}%)")
    elif own - rand >= EDGE_MARGIN and nj >= 2 and beats >= nj - 1:
        msg.append(f"the entry adds {own - rand:+.2f}% a trade over random entries with the same exit (better in {beats} of {nj} periods"
                   + (")" if nj == len(own_per) else f" judged; {why_not or 'others without trades'} not judged)"))
    elif own - rand >= EDGE_MARGIN and nj < 2:
        msg.append(f"beats random entries with the same exit on average ({own:+.2f}% vs {rand:+.2f}% a trade) but only {nj} of "
                   f"{len(own_per)} periods can be judged ({why_not or 'no trades'}): not judged")
    elif own - rand >= EDGE_MARGIN:          # wording fixed 2026-12-10: it does beat random on average, just not steadily
        msg.append(f"beats random entries with the same exit on average ({own:+.2f}% vs {rand:+.2f}% a trade) but only in "
                   f"{beats} of {nj} periods: not steady enough to call an edge")
    else:
        msg.append(f"random entries with the same exit do about as well ({rand:+.2f}% vs {own:+.2f}% a trade): the profit comes "
                   "from the exit or the market's direction, not the entry")
    if hours:
        good = sum(1 for h in hours if h is not None and h > 0)
        msg.append(f"{good} of {len(hours)} other hours also make money" + (" (the hour isn't special)" if good > len(hours) / 2 else ""))
    return "; ".join(msg)


# ---------- why a strategy doesn't work, and an honest attempt to fix it (Brandon, 2026-12-09)
DIRECTION_MARGIN = 0.3       # % per trade (24 h, before costs) vs random entries
RESCUE_MAX = 16              # rescue versions tried per run


def mood_pnl(trades):
    """Money made per market mood at entry (up / down / choppy): {mood: [pnl, trades, won, lost]}."""
    last, out = {}, {}
    for t in trades:
        if t.get("side") in ("buy", "short"):
            last[t["symbol"]] = t.get("regime") or "unknown"
        elif t.get("side") in ("sell", "cover") and t.get("pnl") is not None:
            m = last.pop(t["symbol"], "unknown")
            x = out.setdefault(m, [0.0, 0, 0.0, 0.0])
            x[0] += t["pnl"]
            x[1] += 1
            x[2 if t["pnl"] > 0 else 3] += abs(t["pnl"])
    return out


def _gross(results):
    """Average move in the trade's direction 24 h after entry, before costs (entry-weighted), over these results."""
    tot = n = 0.0
    for r in results:
        e = (r.get("entry_exit") or {})
        g = ((e.get("gross") or {}).get("24h") or {}).get("all")
        if g is not None and e.get("entries"):
            tot += g * e["entries"]
            n += e["entries"]
    return tot / n if n else None


def _menu(results):
    """Average result per trade of each exit on the menu, and of the strategy's own exits (entry-weighted)."""
    from bot.lab import exitlab
    acc, own = {}, [0.0, 0]
    for r in results:
        e = r.get("entry_exit") or {}
        k = e.get("entries") or 0
        for name, _ in exitlab.MENU:
            v = ((e.get("menu") or {}).get(name) or {}).get("all")
            if v is not None and k:
                a = acc.setdefault(name, [0.0, 0])
                a[0] += v * k
                a[1] += k
        a = (e.get("actual") or {})
        vals = [v for v in (a.get("learn"), a.get("check")) if v is not None]
        if vals and k:
            own[0] += sum(vals) / len(vals) * k
            own[1] += k
    return {n: a[0] / a[1] for n, a in acc.items() if a[1]}, (own[0] / own[1] if own[1] else None)


RESCUE_LEARN = (0,)          # rescue fixes are picked on period 1 only (panel 2026-12-12: periods 1-2 left period 2 judged
                             # on the data its fix was picked on, and period 4 overlaps the 90-day test)


def diagnose(sid, per_results, per_trades, base_gross, learn=(0, 1), base_up=None, side="long"):
    """Why it doesn't work: costs vs direction, exits, and which market. Returns (plain text, fixes chosen on the
    learn periods only)."""
    all_r = [r for r in per_results if r]
    g_all = _gross(all_r)
    g_learn = _gross([per_results[i] for i in learn if per_results[i]])
    menu, own = _menu([per_results[i] for i in learn if per_results[i]])
    moods = {}
    for i in learn:
        for m, x in mood_pnl(per_trades[i]).items():
            y = moods.setdefault(m, [0.0, 0, 0.0, 0.0])
            for j in range(4):
                y[j] += x[j]
    moods_all = {}
    for tr in per_trades:
        for m, x in mood_pnl(tr).items():
            y = moods_all.setdefault(m, [0.0, 0, 0.0, 0.0])
            for j in range(4):
                y[j] += x[j]
    words, fixes = [], []
    up = [(r.get("entry_exit") or {}).get("up_first_pct") for r in all_r]
    up = [x for x in up if x is not None]
    up_avg = sum(up) / len(up) if up else None
    if g_all is not None and base_gross is not None:
        if g_all < base_gross - DIRECTION_MARGIN:
            words.append(f"picks the wrong side: before costs its trades moved {g_all:+.2f}% its way after 24 h, random "
                         f"entries {base_gross:+.2f}%")
        elif g_all > base_gross + DIRECTION_MARGIN:
            words.append(f"picks the right side before costs ({g_all:+.2f}% its way after 24 h vs {base_gross:+.2f}% random) "
                         "but doesn't keep enough of it: exits or costs")
        else:
            words.append(f"no real edge before costs ({g_all:+.2f}% its way after 24 h vs {base_gross:+.2f}% random), so "
                         "fees and slippage decide: mostly a cost problem")
    if up_avg is not None and base_up is not None:
        words.append(f"entries: the price went one risk unit its way before one against {up_avg:.0f}% of the time "
                     f"(random entries {base_up:.0f}%)" + (": entry timing looks no better than random" if up_avg <= base_up + 2 else ""))
    good = sorted(((m, x) for m, x in moods_all.items() if m != "unknown" and x[1] >= 20), key=lambda kv: -kv[1][0])
    if good:
        name = {"up": "up", "down": "down", "chop": "choppy"}
        pf_txt = lambda x: f"PF {x[2] / x[3]:.2f}" if x[3] else "no losses"
        txt = ", ".join(f"{name.get(m, m)} markets ${x[0]:+.0f} ({x[1]} trades, {pf_txt(x)})" for m, x in good)
        words.append("by market: " + txt)
    if menu and own is not None:
        best = max(menu, key=menu.get)
        if menu[best] > own + 0.1:
            words.append(f"exit: '{best}' would have averaged {menu[best]:+.2f}% a trade vs {own:+.2f}% with its own exits "
                         f"(period{'s' if len(learn) > 1 else ''} {'-'.join(str(i + 1) for i in learn)})")
    # fixes, chosen on the learn periods only
    lm = sorted(((m, x) for m, x in moods.items() if m in ("up", "down", "chop") and x[1] >= 20 and x[0] > 0),
                key=lambda kv: -kv[1][0])
    tot = sum(x[0] for x in moods.values())
    if lm and lm[0][1][0] > tot:
        fixes.append(("market", {"regime": [m for m, _ in lm]}, "only in " + " / ".join(m for m, _ in lm) + " markets"))
    if menu and own is not None:
        best = max(menu, key=menu.get)
        if menu[best] > own + 0.1 and menu[best] > 0:
            fixes.append(("exit", best, f"exit: {best}"))
    if g_learn is not None and base_gross is not None and g_learn < base_gross - DIRECTION_MARGIN:
        fixes.append(("flip", {"flip": True}, "flipped"))
    up_l = [(per_results[i].get("entry_exit") or {}).get("up_first_pct") for i in learn if per_results[i]]
    up_l = [x for x in up_l if x is not None]
    if side != "short" and up_l and base_up is not None and sum(up_l) / len(up_l) <= base_up + 2:
        fixes.append(("entry", {"entry_order": "limit", "limit_offset": 0.005, "limit_wait_min": 60},
                      "entry: wait for a 0.5% cheaper price (up to 1 h)"))
    return "; ".join(words) or "not enough data", fixes


def hedge_table(variants, per_res, prices):
    """P12100102 (frozen 2026-12-10): every short strategy's trades and random shorts' (SR) with Bitcoin's move taken
    out (bot/lab/hedge.py), per period, and the idea's verdict: hedged makes money in 3 of 4 periods and beats SR hedged
    on average. Per-trade rows stay in memory; only these summaries are saved."""
    shorts = [v for v in variants if not v.get("slow_of") and (v["id"] == "SR" or (v.get("set") or {}).get("side") == "short")]
    per = {v["id"]: [hedge.rows(pr["trades"].get(v["id"], []), prices) for pr in per_res] for v in shorts}
    yard = hedge.mean(sum(per["SR"], [])) if "SR" in per else None
    out = []
    for v in shorts:
        ps = per[v["id"]]
        allr = sum(ps, [])
        if not allr and v["id"] != "SR":            # never traded here (or only Bitcoin): nothing to show
            continue
        out.append({"id": v["id"], "name": v["name"], **hedge.summary(allr), "periods": [hedge.summary(p) for p in ps],
                    "verdict": "yardstick (random shorts)" if v["id"] == "SR" else
                    hedge.short_verdict([hedge.mean(p) for p in ps], hedge.mean(allr), yard)})
    out.sort(key=lambda r: (r["id"] != "SR", -(r["hedged"] if r["hedged"] is not None else -999)))
    return out


def hedge_lines(rows):
    """README section for hedge_table()."""
    if not rows:
        return []
    pc = lambda v: "—" if v is None else f"{v:+.2f}%"
    lines = ["", "## Shorts with Bitcoin's move taken out (idea P12100102)", "",
             "Every short strategy's trades (and random shorts, SR) as if each had been hedged with Bitcoin: hedged % = "
             "trade % + beta x Bitcoin's % over the same hold - 0.2% x beta (the Bitcoin leg's cost); beta = the coin's "
             "30-day beta to Bitcoin from daily returns before the entry day (20+ days, else 1.0), clipped to 0.5-1.5. "
             "Bitcoin's own trades are left out (hedged with itself only the cost would remain). Rule frozen 2026-12-10 "
             "before any hedged number was seen (lab/panel/ideas.json): passes if hedged makes money in 3 of 4 periods "
             "and beats SR hedged on average a trade. A short that only made money because the market fell loses here.", "",
             "| Strategy | Hedged a trade | Before hedging | Bitcoin over the hold | Beta | Trades | "
             + " | ".join(f"Period {k + 1}" for k in range(PERIODS)) + " | Verdict |", "|---" * (7 + PERIODS) + "|"]
    for r in rows:
        per = " | ".join(f"{pc(c['hedged'])} ({c['n']})" for c in r["periods"])
        lines.append(f"| {r['id']}. {r['name'][:60]} | {pc(r['hedged'])} | {pc(r['trade'])} | {pc(r['btc'])} | "
                     f"{'—' if r['beta'] is None else r['beta']} | {r['n']} | {per} | {r['verdict']} |")
    return lines


def rescue_verdict(per, pf, closed, chosen):
    """A fix rescues its strategy when the fixed version passes holds() (periods inside its chosen_on, i.e. the period
    the fix was picked on, left out) AND makes money on average over the periods it traded in that are neither in that
    window nor in the 90-day test (panel 2026-12-12: "later" used to be periods 3-4, and period 4 overlaps the 90 days).
    Returns (holds() result, rescued)."""
    h = holds(per, pf, closed, chosen)
    later = [c["return_pct"] for c in per if c["n"] >= SAT_OUT and not c.get("in_sample") and not c.get("overlaps_90d")]
    return h, h["holds_up"] and bool(later) and sum(later) / len(later) > 0


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1, default=str))
    rows = out["results"]
    nc = out.get("n_coins", out.get("coins"))
    nc = f"{out['n_listed']} coins with a Coinbase perpetual (of {nc} watched; the rest only feed market context)" \
        if out.get("n_listed") is not None else f"{nc} coins"
    lines = ["# The 2-year check", "",
             f"{out['days']} days of 15-minute Coinbase prices ({out['from'][:10]} to {out['to'][:10]}), {nc}, "
             "same engine, fees and slippage as the daily 90-day test, split into four 6-month periods. Each period starts "
             "fresh with $500 (otherwise the house rules end a strategy for good after one bad stretch). A strategy holds "
             "up if, among the periods it traded in (5+ trades; a strategy for one kind of market may sit some out "
             "without penalty), it made money in all but at most one, with a profit factor of 1.1+ over the 2 years and "
             "50+ trades (fewer: too few to judge yet, not a fail), and it also made money on average in the periods it "
             "wasn't picked on. Nothing goes to the contest bot without passing this.", "",
             "Unseen = only the periods that don't overlap the 90-day test the strategies were picked on (marked *): the "
             "fairest view of how they do on prices they were never chosen for. Shown for information; the holds-up rule "
             "is unchanged.", "",
             "Evidence = the per-trade t-stat over the unseen periods' trades (how sure we are the average trade isn't "
             "zero): strong 3+ (what big firms want), fair 2-3, weak under 2. A grade for Brandon, not a pass/fail line.", "",
             "Chart: every checked strategy also runs on 1-hour and 4-hour candles (marked @1h, @4h), each judged as its own "
             "strategy; a strategy only needs to work on one chart size. Coins = coins it made money on, of those it traded 3+ "
             "times over the 2 years: working on many coins is much harder to get by luck than working on one.", "",
             "| Strategy | 90-day test | Average per 6 months | Unseen periods: average / made money | Evidence (unseen t-stat) | Coins | Trades | Profit factor | "
             + " | ".join(f"Period {k + 1}" for k in range(PERIODS)) + " | Holds up |", "|---" * (9 + PERIODS) + "|"]
    for r in rows:
        r90 = "—" if r.get("return_90d") is None else f"{r['return_90d']:+.1f}%"
        per = " | ".join(f"{c['return_pct']:+.1f}% ({c['n']}){'*' if c.get('overlaps_90d') else ''}"
                         f"{' in-sample' if c.get('in_sample') else ''}" for c in r["periods"])
        un = "—" if r.get("unseen_avg_pct") is None else f"{r['unseen_avg_pct']:+.1f}% / {r['unseen_profitable']} of {r['unseen_periods']}"
        ev = f"{r.get('evidence', '—')} ({r['unseen_t']})" if r.get("unseen_t") is not None else r.get("evidence", "—")
        cw = f"{r['coins_won']} of {r['coins_traded']}" if r.get("coins_traded") else "—"
        lines.append(f"| {r['id']}. {r['name'][:60]} | {r90} | {r['avg_period_return_pct']:+.1f}% | {un} | {ev} | {cw} | {r['closed']} | "
                     f"{r.get('profit_factor')} | {per} | {'**holds up**' if r['holds_up'] else r.get('status', 'no')} |")
    if rows:
        lines += ["", "Periods: " + ", ".join(f"{k + 1} = {c['from'][:10]} to {c['to'][:10]}{' (overlaps the 90-day test)' if c.get('overlaps_90d') else ''}"
                                            for k, c in enumerate(rows[0]["periods"]))]
    why = [r for r in rows if r.get("why") and not r["holds_up"]]
    if why:
        lines += ["", "## Why it doesn't work", "",
                  "Before a strategy is given up on: does it pick the wrong side, have no edge before costs, or pick the right "
                  "side but give it back (exits)? And in which market does it win or lose (mood at entry, all 4 periods)?", ""]
        lines += [f"- **{r['id']}**: {r['why']}." for r in why]
    if out.get("rescue"):
        lines += ["", "## Rescue attempts", "",
                  "One fix per strategy, chosen on period 1 only (market filter, exit or flip; until 2026-12-12 periods "
                  "1-2). Period 1 is then the fix's chosen_on (in-sample, left out). Rescued only if the fixed version passes "
                  "the full rule above AND makes money on average in the later periods that don't overlap the 90-day test "
                  "(periods 2-3). Rescued versions join the lab.", "",
                  "| Strategy | Fix | Average per 6 months | Trades | Profit factor | "
                  + " | ".join(f"Period {k + 1}" for k in range(PERIODS)) + " | Rescued |", "|---" * (5 + PERIODS) + "|"]
        for x in out["rescue"]:
            per = " | ".join(f"{c['return_pct']:+.1f}% ({c['n']}){' in-sample' if c.get('in_sample') else ''}" for c in x["periods"])
            lines.append(f"| {x['parent']} | {x['fix']} | {x['avg_period_return_pct']:+.1f}% | {x['closed']} | "
                         f"{x.get('profit_factor')} | {per} | {'**yes**' if x['rescued'] else 'no'} |")
    if any(r.get("regimes") for r in out["results"]):
        lines += ["", "## Bull, bear and sideways markets", "",
                  "Every closed trade by the market's state the day it was opened (bot/lab/regime.py: bull = Bitcoin above its "
                  "200-day average and up over 30 days, bear = below and down, sideways = the rest). Average per trade after "
                  "costs (trades). A strategy that only works in one state fits a kind of market; one rule for one state "
                  "is fine only if that state is part of the rule, set before testing.", "",
                  "| Strategy | Bull / Bear / Sideways | Note |", "|---|---|---|"]
        for r in out["results"]:
            if r.get("regimes"):
                lines.append(f"| {r['id']}. {r['name'][:60]} | {regime.cell(r['regimes'])} | {r['regime_note']} |")
    if out.get("edge_check"):
        pc = lambda v: "—" if v is None else f"{v:+.2f}%"
        lines += ["", "## Is it the entry, or just the exit and the market?", "",
                  "Every strategy that holds up or was rescued, re-run next to twins with the same coins, side and exit: "
                  "random entries at about the same rate and, for a time-of-day rule, the same rule at other hours. A real "
                  f"entry edge beats random entries by {EDGE_MARGIN}%+ a trade in most periods. Only unseen periods are "
                  "judged (since 2026-12-12): periods overlapping the 90-day test or the data a strategy or its fix was "
                  "picked on are shown as \"seen, not judged\" and left out of the per-trade averages too. Random twins of "
                  "a strategy with a \"when\" condition or market moods get their chance per look only from the looks where "
                  "that gate is open (measured on the same context the engine reads). Beta: how much its daily "
                  "results follow Bitcoin (-1 = a plain Bitcoin short).", "",
                  "Costs doubled: the same strategy with fees, slippage and funding all doubled (live results usually come in "
                  "30-50% below tests; a real edge needs that cushion).", "",
                  "| Strategy | Per trade | Random entries, same exit | Per period: it / random | Other hours | Beta to BTC | Costs doubled: per 6 months / per trade | Verdict |",
                  "|---|---|---|---|---|---|---|---|"]
        for e in out["edge_check"]:
            rn = e.get("random_periods_n") or [None] * len(e["own_periods"])
            sk = e.get("skipped_periods") or [False] * len(e["own_periods"])
            per = ", ".join(f"{pc(a)} / {pc(b)}" + ("" if n is None else f" ({n}{'' if n >= TWIN_MIN else ', not judged'})")
                            + (" (seen, not judged)" if k else "")
                            for a, b, n, k in zip(e["own_periods"], e["random_periods"], rn, sk))
            hrs = ", ".join(f"{k.split('at ')[-1]}: {pc(v)}" for k, v in e["hours"].items()) or "—"
            lines.append(f"| {e['id']}. {e['name'][:60]} | {pc(e['own'])} | {pc(e['random'])}"
                         f"{'' if e.get('random_n') is None else ' (' + str(e['random_n']) + ' trades)'} | {per} | {hrs} | "
                         f"{'—' if e['beta_btc'] is None else e['beta_btc']} | "
                         f"{'—' if e.get('double_cost_avg') is None else format(e['double_cost_avg'], '+.1f') + '%'} / "
                         f"{pc(e.get('double_cost_per_trade'))} | {e['verdict']} |")
    if out.get("slow_exit"):
        pc = lambda v: "—" if v is None else f"{v:+.2f}%"
        lines += ["", "## Same entries, held 48 hours (idea P12100101)", "",
                  "Each entry idea with its own exits vs the slow exit H48 (hold 48 hours, fixed 8% stop, no trailing stop, no "
                  "target; half the size per trade), per trade after costs. Random = random entries of the same side held the "
                  "same way (Y~H48 for longs, SR~H48 for shorts). Unseen = periods 1-3. Rule frozen 2026-12-10 before any "
                  "result (lab/panel/ideas.json): exits are the leak if random entries held 48 h lose no more than 0.55% a "
                  "trade; H48 is the better default if it beats the own exits by +0.30% a trade on average over the unseen "
                  "periods in 2 of 3 entries; an entry is real only if its H48 version beats the random one by +0.20% a "
                  "trade in 4 of 4 periods.", "",
                  "| Entry | Own exits | Own exits, unseen | H48 | H48, unseen | H48 trades | Random H48 / unseen | H48 per period: it / random |",
                  "|---|---|---|---|---|---|---|---|"]
        for x in out["slow_exit"]:
            per = ", ".join(f"{pc(a)} / {pc(b)}" for a, b in zip(x["h48_periods"], x["random_periods"]))
            lines.append(f"| {x['id']}. {x['name'][:60]} | {pc(x['own'])} | {pc(x['own_unseen'])} | {pc(x['h48'])} | "
                         f"{pc(x['h48_unseen'])} | {x['trades']} | {pc(x['random'])} / {pc(x['random_unseen'])} | {per} |")
    lines += hedge_lines(out.get("hedged") or [])
    if out.get("not_checked"):
        lines += ["", "Can't be checked here (not failed): " + "; ".join(f"{x['id']} ({x['why']})" for x in out["not_checked"]) + "."]
    if out.get("costly_coins"):
        lines += ["", f"Costly coins (Coinbase futures cost per side above {COST_WARN * 100:.1f}% at today's prices; still "
                  "tested, but short-term trades on them rarely pay): "
                  + ", ".join(f"{s.split('/')[0]} {v:.2f}%" for s, v in sorted(out["costly_coins"].items(), key=lambda kv: -kv[1])) + "."]
    vi = out.get("venue") or {}
    lines += ["", "Each period: return on $500 and (closed trades). Today's coin list is used for the whole 2 years, so "
              "coins that died earlier are missing, which flatters buying strategies.",
              "", f"Coins: {', '.join(s.split('/')[0] for s in out.get('coin_list') or []) or '—'}. Contract list: "
              f"{vi.get('from', '—')}, {vi.get('contracts', '—')} contracts, updated {vi.get('updated') or 'unknown'}. "
              f"Code: {out.get('commit') or 'unknown'}.", ""]
    (folder / "README.md").write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=730)
    ap.add_argument("--top", type=int, default=12)
    ap.add_argument("--backfill-chosen-on", action="store_true",
                    help="one-off: set chosen_on on active rescues (RS) in lab/strategies.json, then exit (no check)")
    a = ap.parse_args()
    lab = ROOT / "lab"
    if a.backfill_chosen_on:
        runs = []
        try:                              # every committed 2-year run (a shallow clone only has the latest)
            log = subprocess.run(["git", "log", "--format=%H", "--", "lab/longcheck/results.json"], cwd=ROOT,
                                 capture_output=True, text=True, timeout=60).stdout.split()
            for h in log:
                txt = subprocess.run(["git", "show", f"{h}:lab/longcheck/results.json"], cwd=ROOT, capture_output=True,
                                     text=True, timeout=60).stdout
                try:
                    runs.append(json.loads(txt))
                except ValueError:
                    pass
        except (OSError, subprocess.SubprocessError):
            pass
        path = lab / "strategies.json"
        doc = json.loads(path.read_text())
        done = backfill_chosen_on(doc, runs)
        for sid, c, how in done:
            print(f"  {sid}: {c} ({how})", flush=True)
        if any(c for _, c, _ in done):
            path.write_text(json.dumps(doc, indent=1))
        print(f"backfill: {sum(1 for _, c, _ in done if c)} set, {len(runs)} 2-year runs read", flush=True)
        return 0
    doc = load()
    try:
        past = json.loads((lab / "backtest" / "results.json").read_text())["results"]
    except (OSError, ValueError, KeyError):
        past = []
    try:
        b90 = json.loads((lab / "backtest" / "results.json").read_text())
        window = (b90.get("from"), b90.get("to"))
    except (OSError, ValueError):
        window = None
    try:
        prev = json.loads((lab / "longcheck" / "results.json").read_text())
    except (OSError, ValueError):
        prev = {}
    variants, skipped = pick(doc, past, a.top, keep=kept_from(prev))
    variants += chart_versions(variants)
    ret90 = {r["id"]: r.get("return_pct") for r in past}
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
    variants += slow_exit_versions(variants, base_p)
    from bot.lab import venue
    # the committed contract list (the daily job refreshes it): refreshing here changed a tracked file the save step
    # doesn't commit, so the pull before the push failed (runs of 2026-12-08/09)
    symbols = venue.lab_symbols(json.loads((ROOT / "state" / "universe.json").read_text())["symbols"])
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    md = market_data()
    print(f"2-year check of {len(variants)} strategies: {', '.join(v['id'] for v in variants)}", flush=True)
    from bot.lab import cache
    bars = cache.bars(md, symbols, end - timedelta(days=a.days + 9), end, "15Min",
                      lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf), 15)
    # Bitcoin from 210 days earlier, so the market's state (200-day average) is known from the first day
    btc_long = cache.bars(md, ["BTC/USD"], end - timedelta(days=a.days + 9 + 210), end, "15Min",
                          lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf), 15).get("BTC/USD")
    reg = regime.daily(btc_long or bars.get("BTC/USD") or [])
    timeline = None
    try:
        from bot.lab import context
        timeline = context.build(symbols, md, days=a.days + 9, log=lambda m: print(m, flush=True), stock_period="2y")
    except Exception as e:            # noqa: BLE001 - strategies that need context just won't trade
        print(f"market context failed: {e}", flush=True)
    # Each 6-month period starts fresh with $500: over 2 years the house rules (half of every profit to the vault,
    # stop below the floor) would otherwise end a strategy for good after one bad stretch, hiding later markets.
    first = min(parse(v[0]["t"]) for v in bars.values() if v) + timedelta(days=WARMUP_DAYS)
    span = (end - first) / PERIODS
    per_res = []
    for k in range(PERIODS):
        p0, p1 = first + span * k, first + span * (k + 1)
        print(f"period {k + 1}: {iso(p0)[:10]} to {iso(p1)[:10]}", flush=True)
        per_res.append(run_parallel(slice_bars(bars, p0 - timedelta(days=WARMUP_DAYS), p1), base_p, variants,
                                    timeline=timeline, candle=timedelta(minutes=15), warmup_days=WARMUP_DAYS, states=reg,
                                    progress=lambda t: print("  at", iso(t), flush=True)))
    rows = []
    for v in variants:
        if v.get("slow_of"):            # H48 versions: only in their own table (never rescued, edge-checked or joined)
            continue
        rs = [{r["id"]: r for r in pr["results"]}.get(v["id"]) for pr in per_res]
        if not all(rs):
            continue
        per = [{"from": pr["from"], "to": pr["to"], "return_pct": r["return_pct"], "n": r["closed"],
                "pf": r.get("profit_factor"), "max_drawdown_pct": r.get("max_drawdown_pct")} for pr, r in zip(per_res, rs)]
        for c, o in zip(per, overlaps(per, window)):
            c["overlaps_90d"] = o
        pf, n = pooled([pr["trades"][v["id"]] for pr in per_res])
        cw, ct = coins_won([pr["trades"][v["id"]] for pr in per_res])
        br = regime.by_regime([pr["trades"][v["id"]] for pr in per_res], reg)
        ut = scorecard.t_stat([t.get("pnl_pct") for pr, c in zip(per_res, per) if not c.get("overlaps_90d")
                               for t in pr["trades"][v["id"]] if t.get("side") in ("sell", "cover")])
        rows.append({"id": v["id"], "name": v["name"], "return_90d": ret90.get(v["id"]),
                     "unseen_t": ut, "evidence": scorecard.evidence(ut), "coins_won": cw, "coins_traded": ct,
                     "regimes": br, "regime_note": regime.summary(br),
                     "avg_period_return_pct": round(sum(c["return_pct"] for c in per) / PERIODS, 1),
                     "closed": n, "profit_factor": pf, "periods": per, **holds(per, pf, n, v.get("chosen_on"))})
    rows.sort(key=lambda r: (not r["holds_up"], -r["avg_period_return_pct"]))
    # why the failures fail, and one honest rescue attempt each: the fix is chosen on periods 1-2 only, then the
    # fixed version must pass the full rule AND make money on average in periods 3-4, which it wasn't fixed on
    def yardstick(cid):
        """Random entries' 24 h move and 'up first' share: Y for longs, SR for shorts (2026-12-10: shorts were judged
        against random longs, which in a falling market credits every short with the market's fall)."""
        ys = [{r["id"]: r for r in pr["results"]}.get(cid) for pr in per_res]
        ys = [y for y in ys if y]
        ups = [(y.get("entry_exit") or {}).get("up_first_pct") for y in ys]
        ups = [u for u in ups if u is not None]
        return _gross(ys), (sum(ups) / len(ups) if ups else None)
    yard = {"long": yardstick("Y"), "short": yardstick("SR")}
    if yard["short"][0] is None:
        yard["short"] = yard["long"]
    by_id = {v["id"]: v for v in variants}
    rescue = []
    for r in rows:
        res_v = [{x["id"]: x for x in pr["results"]}.get(r["id"]) for pr in per_res]
        side = by_id[r["id"]].get("set", {}).get("side", "long")
        base, base_up = yard["short" if side == "short" else "long"]
        r["why"], fixes = diagnose(r["id"], res_v, [pr["trades"].get(r["id"], []) for pr in per_res], base,
                                   learn=RESCUE_LEARN, base_up=base_up, side=side)
        if r["holds_up"] or r["id"] in CONTROLS or r["status"] != "fails":
            continue
        for kind, fix, label in fixes[:2]:
            s0 = by_id[r["id"]]
            if kind == "exit":
                from bot.lab import exitlab
                from bot.lab.variants import params_for
                extra = exitlab.settings_for(fix, params_for(s0, base_p))
            else:
                extra = fix
            picked = [per_res[i] for i in RESCUE_LEARN]           # the fix was picked here: never judged on it
            rescue.append({**s0, "id": f"{s0['id']}~{kind}", "name": f"{s0['name']} · {label}", "parent": s0["id"],
                           "fix": label, "set": {**s0.get("set", {}), **extra},
                           "chosen_on": widen(s0.get("chosen_on"), picked[0]["from"], picked[-1]["to"],
                                              "2-year rescue fix")})
    rescue = rescue[:RESCUE_MAX]
    rescued_rows = []
    if rescue:
        print(f"rescue attempts: {len(rescue)}", flush=True)
        rp = []
        for k in range(PERIODS):
            p0, p1 = first + span * k, first + span * (k + 1)
            rp.append(run_parallel(slice_bars(bars, p0 - timedelta(days=WARMUP_DAYS), p1), base_p, rescue, timeline=timeline,
                                   candle=timedelta(minutes=15), warmup_days=WARMUP_DAYS, states=reg))
        for v in rescue:
            rs = [{r["id"]: r for r in pr["results"]}.get(v["id"]) for pr in rp]
            if not all(rs):
                continue
            per = [{"from": pr["from"], "to": pr["to"], "return_pct": r["return_pct"], "n": r["closed"],
                    "pf": r.get("profit_factor")} for pr, r in zip(rp, rs)]
            for c, o in zip(per, overlaps(per, window)):
                c["overlaps_90d"] = o
            pf, n = pooled([pr["trades"][v["id"]] for pr in rp])
            h, ok = rescue_verdict(per, pf, n, v.get("chosen_on"))
            rescued_rows.append({"id": v["id"], "parent": v["parent"], "fix": v["fix"], "periods": per, "closed": n,
                                 "profit_factor": pf, "avg_period_return_pct": round(sum(c["return_pct"] for c in per) / PERIODS, 1),
                                 **h, "rescued": ok, "strategy": {k: v[k] for k in ("id", "name", "family", "check_every", "set", "parent", "fix", "chosen_on") if k in v}})
    # the winners (holding up or rescued) next to their twins
    cands = [by_id[r["id"]] for r in rows if r["holds_up"] and r["id"] not in CONTROLS] + \
            [x["strategy"] for x in rescued_rows if x["rescued"]]
    edge_rows = []
    if cands:
        n_of = {r["id"]: r["closed"] for r in rows} | {x["id"]: x["closed"] for x in rescued_rows}
        days_by = coin_days(bars, first, end)
        gs = None
        if any(has_gate(c) for c in cands):        # how often each "when"/mood gate is open, for the twins' rate
            gs = gate_samples(bars, timeline, first, end, sorted({c.get("set", {}).get("chart", 15) for c in cands if has_gate(c)}))
        tw = [t for c in cands for t in twins(c, n_of.get(c["id"], 50), looks=twin_looks(c, days_by, reg, base_p, gs))]
        tw += [{**c, "id": f"{c['id']}~2xcost", "name": f"{c['name']} · costs doubled", "twin_of": c["id"],
                "twin": "costs doubled", "family": c["family"], "set": {**c.get("set", {}), "cost_x": 2.0}} for c in cands]
        print(f"edge check: {len(cands)} winners, {len(tw)} twins", flush=True)
        ep = []
        for k in range(PERIODS):
            p0, p1 = first + span * k, first + span * (k + 1)
            ep.append(run_parallel(slice_bars(bars, p0 - timedelta(days=WARMUP_DAYS), p1), base_p, cands + tw,
                                   timeline=timeline, candle=timedelta(minutes=15), warmup_days=WARMUP_DAYS, states=reg))
        unjudged = {x["id"]: [bool(c.get("overlaps_90d") or c.get("in_sample")) for c in x["periods"]]
                    for x in rows + rescued_rows}
        for c in cands:
            trs = lambda vid: [pr["trades"].get(vid, []) for pr in ep]
            own_per, rid = [per_trade(t) for t in trs(c["id"])], f"{c['id']}~random"
            rand_per = [per_trade(t) for t in trs(rid)]
            rand_n = [closed_n(t) for t in trs(rid)]
            skip = unjudged.get(c["id"]) or [False] * len(ep)
            judged = lambda vid: sum((t for t, s in zip(trs(vid), skip) if not s), [])
            own, rand = per_trade(judged(c["id"])), per_trade(judged(rid))
            hrs = [t for t in tw if t["twin_of"] == c["id"] and t["family"] != "random" and t["twin"] != "costs doubled"]
            dbl = [pr["results"] for pr in ep]
            dbl = [({x["id"]: x for x in res}.get(f"{c['id']}~2xcost") or {}).get("return_pct") for res in dbl]
            dbl = [x for x in dbl if x is not None]
            hours = {t["twin"]: per_trade(sum(trs(t["id"]), [])) for t in hrs}
            betas = [((({x["id"]: x for x in pr["results"]}.get(c["id"]) or {}).get("score") or {}).get("beta_btc")) for pr in ep]
            betas = [b for b in betas if b is not None]
            edge_rows.append({"id": c["id"], "name": c["name"], "own": own, "random": rand, "own_periods": own_per,
                              "random_n": sum(rand_n), "random_periods_n": rand_n,
                              "random_periods": rand_per, "hours": hours,
                              "beta_btc": round(sum(betas) / len(betas), 2) if betas else None,
                              "double_cost_avg": round(sum(dbl) / len(dbl), 1) if dbl else None,
                              "double_cost_per_trade": per_trade(sum(trs(f"{c['id']}~2xcost"), [])),
                              "skipped_periods": skip,
                              "verdict": edge_verdict(own, rand, own_per, rand_per, list(hours.values()), rand_n, skip)})
    out = {"at": iso(datetime.now(timezone.utc)), "from": per_res[0]["from"], "to": per_res[-1]["to"], "days": a.days,
           "coins": per_res[-1]["coins"], "n_coins": len(bars), "coin_list": sorted(bars),
           "n_listed": len(tradable({"id": "_", "set": {}}, sorted(bars), base_p)), "venue": venue.info(),
           "costly_coins": costly(sorted(bars)), "commit": code_commit(), "window_90d": list(window) if window else None,
           "not_checked": [{"id": s["id"], "name": s["name"], "why": why} for s, why in skipped], "results": rows,
           "rescue": rescued_rows, "edge_check": edge_rows, "hedged": hedge_table(variants, per_res, hedge.Prices(bars)),
           "slow_exit": slow_exit_table(variants, per_res, [not o for o in overlaps(
               [{"from": pr["from"], "to": pr["to"]} for pr in per_res], window)])}
    write(out, lab / "longcheck")
    joins = [x["strategy"] for x in rescued_rows if x["rescued"]]
    # a strategy that only works on a bigger chart joins the lab too, when it holds up and its entry beats random
    # entries with the same exit (Brandon, 2026-12-09)
    real = {e["id"] for e in edge_rows if "the entry adds" in e["verdict"]}
    for r in rows:
        if r["holds_up"] and r["id"] in real and by_id[r["id"]].get("chart_of"):
            v = by_id[r["id"]]
            joins.append({**v, "parent": v["chart_of"], "fix": f"{v['set']['chart'] // 60}-hour chart"})
    (lab / "longcheck" / "rescued.json").write_text(json.dumps(joins, indent=1))
    for r in rows:
        print(f"  {r['id']}: {r['avg_period_return_pct']:+.1f}% per 6 months, {r['closed']} trades, PF {r['profit_factor']}, "
              f"profitable in {r['periods_profitable']}/{r.get('periods_active', PERIODS)} periods traded -> {r['status']}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
