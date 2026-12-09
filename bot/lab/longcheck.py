"""The 2-year check: does a strategy still work outside the last 90 days?

    python -m bot.lab.longcheck --days 730 --top 12

Why (2026-12-08): the daily job tests 90 days, which can be one kind of market (the last 90 days were a crypto
sell-off). Grok's lab tests 3 years and found that most strategies that look good on a few months don't hold up.
No strategy goes to the contest bot before it passes this check (docs/lab.md).

What it does: replays the contest rules (A), the random controls (Y, Z) and the daily job's best strategies on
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

ROOT = Path(__file__).resolve().parent.parent.parent
PERIODS = 4
CONTROLS = ("A", "Y", "Z")
COST_WARN = 0.003            # per side: above this, short-term trades on the coin rarely pay (listed, never dropped)
# settings that only change how a trade ends or how big it is: strategies differing only in these share one entry idea
EXIT_KEYS = {"stop_atr", "stop_min", "stop_max", "trail_start_r", "trail_atr", "time_stop_hours", "time_stop_min_gain",
             "take_profit_r", "fee", "slippage", "funding_per_hour", "venue", "position_pct", "max_positions",
             "cooldown_hours_after_loss", "record_features"}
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


def pick(doc, results, top):
    """The contest rules, the random controls, strategies marked "long_check": true (rare-trade ideas the 90 days
    can't judge, tested here whatever their 90-day result) and the daily job's best active strategies: one per entry
    idea (the best 90-day one), up to `top`. Returns (strategies to test, [(strategy, why it can't be checked)])."""
    act = {s["id"]: s for s in doc["strategies"] if s.get("status", "active") == "active"}
    skipped = [(s, unjudgeable(s)) for s in act.values() if unjudgeable(s)]
    forced = [i for i, s in act.items() if s.get("long_check") and i not in CONTROLS and not unjudgeable(s)]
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


def verdict(per, pf, closed):
    good = sum(1 for c in per if c["return_pct"] > 0)
    return {"periods_profitable": good, "holds_up": good >= PERIODS - 1 and (pf or 0) >= 1.1 and closed >= 50}


def holds(per, pf, closed):
    """The full rule (Claude's decision 2026-12-09, Brandon left it to Claude): profit in 3 of the 4 periods, profit
    factor 1.1+, 50+ trades, AND over the periods that don't overlap the 90-day test the strategy was picked on:
    profit in at least 2 of the 3 and a profit on average (two tiny wins and one big loss don't pass), so a strategy
    can't pass just by fitting the recent market."""
    v, u = verdict(per, pf, closed), unseen(per)
    need = max(1, u["unseen_periods"] - 1)
    v["holds_up"] = v["holds_up"] and u["unseen_profitable"] >= need and (u["unseen_avg_pct"] or 0) > 0
    return {**v, **u}


def unseen(per):
    """Only the periods that don't overlap the 90-day test: average return and how many made money. Part of the
    holds-up rule since 2026-12-09 (see holds())."""
    rest = [c for c in per if not c.get("overlaps_90d")]
    if not rest:
        return {"unseen_periods": 0, "unseen_avg_pct": None, "unseen_profitable": 0}
    return {"unseen_periods": len(rest), "unseen_avg_pct": round(sum(c["return_pct"] for c in rest) / len(rest), 1),
            "unseen_profitable": sum(1 for c in rest if c["return_pct"] > 0)}


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1, default=str))
    rows = out["results"]
    nc = out.get("n_coins", out.get("coins"))
    lines = ["# The 2-year check", "",
             f"{out['days']} days of 15-minute Coinbase prices ({out['from'][:10]} to {out['to'][:10]}), {nc} coins, "
             "same engine, fees and slippage as the daily 90-day test, split into four 6-month periods. Each period starts "
             "fresh with $500 (otherwise the house rules end a strategy for good after one bad stretch). A strategy holds "
             "up only if it made money in 3 of the 4 periods, with a profit factor of 1.1+ over all of them and 50+ trades. "
             "Nothing goes to the contest bot without passing this.", "",
             "Unseen = only the periods that don't overlap the 90-day test the strategies were picked on (marked *): the "
             "fairest view of how they do on prices they were never chosen for. Shown for information; the holds-up rule "
             "is unchanged.", "",
             "| Strategy | 90-day test | Average per 6 months | Unseen periods: average / made money | Trades | Profit factor | "
             + " | ".join(f"Period {k + 1}" for k in range(PERIODS)) + " | Holds up |", "|---" * (7 + PERIODS) + "|"]
    for r in rows:
        r90 = "—" if r.get("return_90d") is None else f"{r['return_90d']:+.1f}%"
        per = " | ".join(f"{c['return_pct']:+.1f}% ({c['n']}){'*' if c.get('overlaps_90d') else ''}" for c in r["periods"])
        un = "—" if r.get("unseen_avg_pct") is None else f"{r['unseen_avg_pct']:+.1f}% / {r['unseen_profitable']} of {r['unseen_periods']}"
        lines.append(f"| {r['id']}. {r['name'][:60]} | {r90} | {r['avg_period_return_pct']:+.1f}% | {un} | {r['closed']} | "
                     f"{r.get('profit_factor')} | {per} | {'**yes**' if r['holds_up'] else 'no'} |")
    if rows:
        lines += ["", "Periods: " + ", ".join(f"{k + 1} = {c['from'][:10]} to {c['to'][:10]}{' (overlaps the 90-day test)' if c.get('overlaps_90d') else ''}"
                                            for k, c in enumerate(rows[0]["periods"]))]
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
    a = ap.parse_args()
    lab = ROOT / "lab"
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
    variants, skipped = pick(doc, past, a.top)
    ret90 = {r["id"]: r.get("return_pct") for r in past}
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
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
                                    timeline=timeline, candle=timedelta(minutes=15), warmup_days=WARMUP_DAYS,
                                    progress=lambda t: print("  at", iso(t), flush=True)))
    rows = []
    for v in variants:
        rs = [{r["id"]: r for r in pr["results"]}.get(v["id"]) for pr in per_res]
        if not all(rs):
            continue
        per = [{"from": pr["from"], "to": pr["to"], "return_pct": r["return_pct"], "n": r["closed"],
                "pf": r.get("profit_factor"), "max_drawdown_pct": r.get("max_drawdown_pct")} for pr, r in zip(per_res, rs)]
        for c, o in zip(per, overlaps(per, window)):
            c["overlaps_90d"] = o
        pf, n = pooled([pr["trades"][v["id"]] for pr in per_res])
        rows.append({"id": v["id"], "name": v["name"], "return_90d": ret90.get(v["id"]),
                     "avg_period_return_pct": round(sum(c["return_pct"] for c in per) / PERIODS, 1),
                     "closed": n, "profit_factor": pf, "periods": per, **holds(per, pf, n)})
    rows.sort(key=lambda r: (not r["holds_up"], -r["avg_period_return_pct"]))
    out = {"at": iso(datetime.now(timezone.utc)), "from": per_res[0]["from"], "to": per_res[-1]["to"], "days": a.days,
           "coins": per_res[-1]["coins"], "n_coins": len(bars), "coin_list": sorted(bars), "venue": venue.info(),
           "costly_coins": costly(sorted(bars)), "commit": code_commit(), "window_90d": list(window) if window else None,
           "not_checked": [{"id": s["id"], "name": s["name"], "why": why} for s, why in skipped], "results": rows}
    write(out, lab / "longcheck")
    for r in rows:
        print(f"  {r['id']}: {r['avg_period_return_pct']:+.1f}% per 6 months, {r['closed']} trades, PF {r['profit_factor']}, "
              f"profitable in {r['periods_profitable']}/{PERIODS} periods -> {'HOLDS UP' if r['holds_up'] else 'no'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
