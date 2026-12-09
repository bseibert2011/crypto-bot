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
Writes lab/longcheck/results.json and lab/longcheck/README.md. Runs weekly on GitHub (workflow "lab long check").
"""
import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot.data import market_data
from bot.lab.backtest import WARMUP_DAYS, fetch_history, run_parallel
from bot.lab.engine import iso, parse
from bot.lab.variants import load

ROOT = Path(__file__).resolve().parent.parent.parent
PERIODS = 4
CONTROLS = ("A", "Y", "Z")


def pick(doc, results, top):
    """The contest rules, the random controls and the daily job's best active strategies."""
    act = {s["id"]: s for s in doc["strategies"] if s.get("status", "active") == "active"}
    ranked = [r["id"] for r in sorted(results, key=lambda r: -r.get("return_pct", -999))
              if r["id"] in act and r["id"] not in CONTROLS and r.get("closed", 0) >= 20]
    ids = [i for i in CONTROLS if i in act] + ranked[:top]
    return [act[i] for i in ids]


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


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1, default=str))
    rows = out["results"]
    lines = ["# The 2-year check", "",
             f"{out['days']} days of 15-minute Coinbase prices ({out['from'][:10]} to {out['to'][:10]}), {out['coins']} coins, "
             "same engine, fees and slippage as the daily 90-day test, split into four 6-month periods. Each period starts "
             "fresh with $500 (otherwise the house rules end a strategy for good after one bad stretch). A strategy holds "
             "up only if it made money in 3 of the 4 periods, with a profit factor of 1.1+ over all of them and 50+ trades. "
             "Nothing goes to the contest bot without passing this.", "",
             "| Strategy | 90-day test | Average per 6 months | Trades | Profit factor | "
             + " | ".join(f"Period {k + 1}" for k in range(PERIODS)) + " | Holds up |", "|---" * (6 + PERIODS) + "|"]
    for r in rows:
        r90 = "—" if r.get("return_90d") is None else f"{r['return_90d']:+.1f}%"
        per = " | ".join(f"{c['return_pct']:+.1f}% ({c['n']})" for c in r["periods"])
        lines.append(f"| {r['id']}. {r['name'][:60]} | {r90} | {r['avg_period_return_pct']:+.1f}% | {r['closed']} | "
                     f"{r.get('profit_factor')} | {per} | {'**yes**' if r['holds_up'] else 'no'} |")
    if rows:
        lines += ["", "Periods: " + ", ".join(f"{k + 1} = {c['from'][:10]} to {c['to'][:10]}"
                                            for k, c in enumerate(rows[0]["periods"]))]
    lines += ["", "Each period: return on $500 and (closed trades). Today's coin list is used for the whole 2 years, so "
              "coins that died earlier are missing, which flatters buying strategies.", ""]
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
    variants = pick(doc, past, a.top)
    ret90 = {r["id"]: r.get("return_pct") for r in past}
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
    from bot.lab import venue
    venue.refresh()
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
        pf, n = pooled([pr["trades"][v["id"]] for pr in per_res])
        rows.append({"id": v["id"], "name": v["name"], "return_90d": ret90.get(v["id"]),
                     "avg_period_return_pct": round(sum(c["return_pct"] for c in per) / PERIODS, 1),
                     "closed": n, "profit_factor": pf, "periods": per, **verdict(per, pf, n)})
    rows.sort(key=lambda r: (not r["holds_up"], -r["avg_period_return_pct"]))
    out = {"at": iso(datetime.now(timezone.utc)), "from": per_res[0]["from"], "to": per_res[-1]["to"], "days": a.days,
           "coins": per_res[-1]["coins"], "results": rows}
    write(out, lab / "longcheck")
    for r in rows:
        print(f"  {r['id']}: {r['avg_period_return_pct']:+.1f}% per 6 months, {r['closed']} trades, PF {r['profit_factor']}, "
              f"profitable in {r['periods_profitable']}/{PERIODS} periods -> {'HOLDS UP' if r['holds_up'] else 'no'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
