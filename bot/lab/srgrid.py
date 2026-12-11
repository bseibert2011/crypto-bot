"""Support and resistance by Brandon's rules, tested (2026-12-11, docs/sr-rules.md, bot/lab/sr.py).

Every way the rules can be traded, fixed before testing, over 2 years (four 6-month periods, each starting fresh),
trading on the 1-hour chart:

  entry         zone bounce, zone break (2 closes beyond), role-reversal retest, uptrend-line bounce, downtrend-line break
  lines drawn   on the 1-hour, 4-hour or daily chart (pivots N = 3 intraday, 5 daily; 200 candles of history)
  touches       2+ (valid) or 3+ (strong)
  side          long, and short (the same rules upside down)

60 ways, next to random entries with the same exits. A real edge shows up in most of the ways a pattern can be drawn.
Also writes "levels-now.md": the rules' own report (every pivot, date and price) for Bitcoin, Ethereum and Solana on
today's daily and 4-hour charts, so the lines can be checked by eye.

  python -m bot.lab.srgrid            (GitHub: lab-srgrid.yml, on demand)
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot.data import market_data
from bot.lab import cache, regime, sr, venue
from bot.lab.backtest import fetch_history, run_parallel
from bot.lab.engine import aggregate, iso
from bot.lab.levelgrid import BOUNCE, RUNNER
from bot.lab.longcheck import coins_won, per_trade, slice_bars

ROOT = Path(__file__).resolve().parents[2]
DAYS, PERIODS, HISTORY = 730, 4, 200
MODES = [("zone_bounce", "Support zone bounce", BOUNCE), ("zone_break", "Resistance zone break", RUNNER),
         ("flip_retest", "Role-reversal retest", BOUNCE), ("trend_bounce", "Uptrend-line bounce", BOUNCE),
         ("trend_break", "Downtrend-line break", RUNNER)]
CHARTS = [(60, "1-hour"), (240, "4-hour"), (1440, "daily")]
BASE = {"chart": 60, "lvl_look": HISTORY, "lvl_recent": 24, "use_btc_filter": False, "stop_atr": 2.5, "stop_min": 0.01,
        "stop_max": 0.10}
WARM = {60: 12, 240: 40, 1440: HISTORY + 10}           # days of history each line chart needs before trading


def grid():
    out = []
    for mode, title, ex in MODES:
        for ch, cname in CHARTS:
            for need in (2, 3):
                for side in ("long", "short"):
                    st = {**BASE, **ex, "sr_mode": mode, "sr_touches": need, "lvl_chart": ch}
                    if side == "short":
                        st["side"] = "short"
                    out.append({"id": f"S-{mode}-{cname}-{need}-{side}", "family": "sr", "check_every": 15, "set": st,
                                "name": f"{'Short: ' if side == 'short' else ''}{title}, lines on {cname} chart, {need}+ touches",
                                "pattern": title, "side": side, "line": cname, "touches": need})
    for name, ex in (("bounce", BOUNCE), ("runner", RUNNER)):
        for side in ("long", "short"):
            st = {**BASE, **ex, "rand_pct": 0.0015, "rand_seed": 11}
            if side == "short":
                st["side"] = "short"
            out.append({"id": f"R-{name}-{side}", "name": f"Random entries, {name} exit, {side}", "family": "random",
                        "check_every": 15, "set": st, "pattern": f"random ({name} exit)", "side": side, "line": "—",
                        "touches": None})
    return out


def summarize(rows):
    by = {}
    for r in rows:
        if r["id"].startswith("S-"):
            by.setdefault((r["pattern"], r["side"]), []).append(r)
    out = []
    for (pat, side), rs in by.items():
        avgs = sorted(r["avg"] for r in rs)
        best = max(rs, key=lambda r: r["avg"])
        out.append({"pattern": pat, "side": side, "ways": len(rs), "won": sum(1 for r in rs if r["avg"] > 0),
                    "steady": sum(1 for r in rs if r["periods_won"] >= PERIODS - 1 and r["avg"] > 0),
                    "median": avgs[len(avgs) // 2], "best": best["name"], "best_avg": best["avg"]})
    return sorted(out, key=lambda x: (-x["won"], -x["median"]))


def levels_now(bars):
    lines = ["# Support, resistance and trend lines now (Brandon's rules)", "",
             "Drawn by bot/lab/sr.py on the latest Coinbase candles, every pivot listed (date in UTC, price), so the lines "
             "can be checked against a chart. Analysis, not financial advice.", ""]
    for sym in ("BTC/USD", "ETH/USD", "SOL/USD"):
        b = bars.get(sym) or []
        for minutes, name, n in ((1440, "daily", 5), (240, "4-hour", 3)):
            agg = [{k: v for k, v in x.items() if k != "_end"} for x in aggregate(b, minutes)][:-1]   # finished only
            lines += sr.report(agg[-HISTORY:], n, sym.split("/")[0], name)
    return lines


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1))
    pc = lambda v: "—" if v is None else f"{v:+.1f}%"
    pt = lambda v: "—" if v is None else f"{v:+.2f}%"
    lines = ["# Support and resistance by Brandon's rules, tested", "",
             f"Run {out['at']}, 2 years ({out['from'][:10]} to {out['to'][:10]}) in four 6-month periods, each starting fresh, "
             "trading on the 1-hour chart; lines by docs/sr-rules.md (bot/lab/sr.py). 60 ways, all set before testing: a real "
             "edge wins in most of the ways its pattern can be drawn, not in one.", "",
             "## By pattern", "", "| Pattern | Side | Ways that made money | Steady (3+ of 4 periods) | Median per 6 months | Best way | Best |",
             "|---|---|---|---|---|---|---|"]
    for s in out["summary"]:
        lines.append(f"| {s['pattern']} | {s['side']} | {s['won']} of {s['ways']} | {s['steady']} | {pc(s['median'])} | "
                     f"{s['best']} | {pc(s['best_avg'])} |")
    lines += ["", "## Yardsticks: random entries with the same exits", "", "| Yardstick | Per 6 months | Per trade | Trades |",
              "|---|---|---|---|"]
    for r in out["rows"]:
        if r["id"].startswith("R-"):
            lines.append(f"| {r['name']} | {pc(r['avg'])} | {pt(r['per_trade'])} | {r['trades']} |")
    lines += ["", "## Every way", "", "| Way | Per 6 months | Periods | Made money | Per trade | Trades | Coins | Bull / Bear / Sideways per trade |",
              "|---|---|---|---|---|---|---|---|"]
    for r in sorted((r for r in out["rows"] if r["id"].startswith("S-")), key=lambda r: -r["avg"]):
        lines.append(f"| {r['name']} | {pc(r['avg'])} | {', '.join(pc(x) for x in r['periods'])} | {r['periods_won']} of {PERIODS} | "
                     f"{pt(r['per_trade'])} | {r['trades']} | {r['coins_won']} of {r['coins_traded']} | {regime.cell(r['regimes'])} |")
    (folder / "README.md").write_text("\n".join(lines) + "\n")


def main():
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
    symbols = venue.lab_symbols(json.loads((ROOT / "state" / "universe.json").read_text())["symbols"])
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    md = market_data()
    fetch = lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf)
    bars = cache.bars(md, symbols, end - timedelta(days=DAYS + max(WARM.values()) + 5), end, "15Min", fetch, 15)
    btc = cache.bars(md, ["BTC/USD"], end - timedelta(days=DAYS + 240), end, "15Min", fetch, 15).get("BTC/USD")
    reg = regime.daily(btc or bars.get("BTC/USD") or [])
    folder = ROOT / "lab" / "srgrid"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "levels-now.md").write_text("\n".join(levels_now(bars)) + "\n")
    vs = grid()
    first = end - timedelta(days=DAYS)
    span = (end - first) / PERIODS
    res = []
    for k in range(PERIODS):
        p0, p1 = first + span * k, first + span * (k + 1)
        print(f"period {k + 1}: {p0.date()} to {p1.date()}, {len(vs)} strategies", flush=True)
        warm = max(WARM.values())
        res.append(run_parallel(slice_bars(bars, p0 - timedelta(days=warm), p1), base_p, vs, timeline=None,
                                candle=timedelta(minutes=15), warmup_days=warm, states=reg))
    rows = []
    for v in vs:
        rr = [{x["id"]: x for x in pr["results"]}.get(v["id"]) or {} for pr in res]
        trs = [pr["trades"].get(v["id"], []) for pr in res]
        periods = [round(r.get("return_pct") or 0.0, 1) for r in rr]
        cw, ct = coins_won(trs)
        rows.append({"id": v["id"], "name": v["name"], "pattern": v["pattern"], "side": v["side"], "line": v["line"],
                     "touches": v["touches"], "periods": periods, "avg": round(sum(periods) / PERIODS, 1),
                     "periods_won": sum(1 for x in periods if x > 0), "trades": sum(r.get("closed") or 0 for r in rr),
                     "per_trade": per_trade(sum(trs, [])), "coins_won": cw, "coins_traded": ct,
                     "regimes": regime.by_regime(trs, reg), "set": v["set"]})
    out = {"at": iso(datetime.now(timezone.utc)), "from": iso(first), "to": iso(end), "rows": rows, "summary": summarize(rows)}
    write(out, folder)
    for s in out["summary"]:
        print(f"{s['pattern']:24} {s['side']:5} made money in {s['won']} of {s['ways']} ways, median {s['median']:+.1f}%", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
