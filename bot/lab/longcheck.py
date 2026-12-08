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
from bot.lab.backtest import fetch_history, run_backtest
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


def periods(trades, start, end, n=PERIODS):
    """Per period: closed trades, money made, profit factor (trades counted by when they were opened)."""
    span = (end - start) / n
    out = [{"from": iso(start + span * k), "to": iso(start + span * (k + 1)), "n": 0, "won": 0.0, "lost": 0.0}
           for k in range(n)]
    for t in trades:
        if t.get("side") not in ("sell", "cover") or t.get("pnl") is None:
            continue
        opened = parse(t["ts"]) - timedelta(hours=float(t.get("held_hours") or 0))
        k = min(n - 1, max(0, int((opened - start) / span)))
        c = out[k]
        c["n"] += 1
        if t["pnl"] >= 0:
            c["won"] += t["pnl"]
        else:
            c["lost"] -= t["pnl"]
    for c in out:
        c["pnl"] = round(c["won"] - c["lost"], 2)
        c["pf"] = round(c["won"] / c["lost"], 2) if c["lost"] else None
        del c["won"], c["lost"]
    return out


def verdict(r, per):
    good = sum(1 for c in per if c["pnl"] > 0)
    holds = good >= PERIODS - 1 and (r.get("profit_factor") or 0) >= 1.1 and r.get("closed", 0) >= 50
    return {"periods_profitable": good, "holds_up": holds}


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1, default=str))
    lines = ["# The 2-year check", "",
             f"{out['days']} days of 15-minute Coinbase prices ({out['from'][:10]} to {out['to'][:10]}), {out['coins']} coins, "
             "same engine, fees and slippage as the daily 90-day test. Split into four 6-month periods. A strategy holds up "
             "only if it made money in 3 of the 4, with a profit factor of 1.1+ overall and 50+ trades. Nothing goes to "
             "the contest bot without passing this.", "",
             "| Strategy | 90-day test | 2 years | Trades | Profit factor | " + " | ".join(f"Period {k + 1}" for k in range(PERIODS))
             + " | Holds up |", "|---" * (6 + PERIODS) + "|"]
    for r in out["results"]:
        per = " | ".join(f"${c['pnl']:+.0f} ({c['n']})" for c in r["periods"])
        r90 = "—" if r.get("return_90d") is None else f"{r['return_90d']:+.1f}%"
        lines.append(f"| {r['id']}. {r['name'][:60]} | {r90} | "
                     f"{r['return_pct']:+.1f}% | {r['closed']} | {r.get('profit_factor')} | {per} | "
                     f"{'**yes**' if r['holds_up'] else 'no'} |")
    lines += ["", "Periods: " + ", ".join(f"{k + 1} = {c['from'][:10]} to {c['to'][:10]}" for k, c in
                                       enumerate(out["results"][0]["periods"])) if out["results"] else "",
              "", "Each period shows money made on $500 of play money and (closed trades). Today's coin list is used for "
              "the whole 2 years, so coins that died earlier are missing, which flatters buying strategies.", ""]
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
    symbols = json.loads((ROOT / "state" / "universe.json").read_text())["symbols"]
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    md = market_data()
    print(f"2-year check of {len(variants)} strategies: {', '.join(v['id'] for v in variants)}", flush=True)
    bars = fetch_history(md, symbols, end - timedelta(days=a.days + 9), end, timeframe="15Min")
    timeline = None
    try:
        from bot.lab import context
        timeline = context.build(symbols, md, days=a.days + 9, log=lambda m: print(m, flush=True), stock_period="2y")
    except Exception as e:            # noqa: BLE001 - strategies that need context just won't trade
        print(f"market context failed: {e}", flush=True)
    res = run_backtest(bars, base_p, variants=variants, timeline=timeline, candle=timedelta(minutes=15),
                       progress=lambda t: print("  at", iso(t), flush=True))
    start, stop = parse(res["from"]), parse(res["to"])
    rows = []
    for r in res["results"]:
        per = periods(res["trades"][r["id"]], start, stop)
        rows.append({"id": r["id"], "name": r["name"], "return_90d": ret90.get(r["id"]), "return_pct": r["return_pct"],
                     "closed": r["closed"], "profit_factor": r.get("profit_factor"), "win_rate": r.get("win_rate"),
                     "max_drawdown_pct": r.get("max_drawdown_pct"), "periods": per, **verdict(r, per),
                     "entry_exit": r.get("entry_exit")})
    rows.sort(key=lambda r: (not r["holds_up"], -r["return_pct"]))
    out = {"at": iso(datetime.now(timezone.utc)), "from": res["from"], "to": res["to"], "days": res["days"],
           "coins": res["coins"], "results": rows}
    write(out, lab / "longcheck")
    for r in rows:
        print(f"  {r['id']}: {r['return_pct']:+.1f}% over 2 years, {r['closed']} trades, PF {r['profit_factor']}, "
              f"profitable in {r['periods_profitable']}/{PERIODS} periods -> {'HOLDS UP' if r['holds_up'] else 'no'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
