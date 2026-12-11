"""Where is the real support or resistance line? (Brandon, 2026-12-10: "did the bot move the resistance line around or
try a different timeframe chart to find the real line?"). The 10 hand-made level strategies each drew their line one
way. This study draws it many ways, all fixed BEFORE testing, and runs every combination over 2 years (four 6-month
periods, each starting fresh), long and short:

  pattern       double bottom, triple bottom, neckline break, resistance break, breakout retest, support bounce
  line drawn on the 1-hour chart it trades on, the 4-hour chart, or the daily chart
  how close     a touch counts within 0.5%, 1% or 2% of the line
  side          long, and short (the same rule upside down: tops, support breaks)

That is 108 ways. Trying 108 ways means a few will win by luck, so the question is not "which one won" but "does a
pattern win in most of the ways its line can be drawn". A real level edge should not depend on one exact placement.
Random entries with the same two exits are the yardstick.

  python -m bot.lab.levelgrid            (GitHub: lab-levelgrid.yml, on demand)
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot.data import market_data
from bot.lab import cache, regime, venue
from bot.lab.backtest import WARMUP_DAYS, fetch_history, run_parallel
from bot.lab.engine import iso, parse
from bot.lab.longcheck import coins_won, per_trade, slice_bars

ROOT = Path(__file__).resolve().parents[2]
DAYS, PERIODS = 730, 4
PATTERNS = [("bottom", 2, "Double bottom"), ("bottom", 3, "Triple bottom"), ("neckline", 2, "Neckline break"),
            ("break", 3, "Resistance break"), ("retest", 2, "Breakout retest"), ("support", 3, "Support bounce")]
LINE_CHARTS = [(None, "1-hour"), (240, "4-hour"), (1440, "daily")]
TOLS = [0.005, 0.01, 0.02]
BOUNCE = {"take_profit_r": 2.0, "trail_start_r": 99, "time_stop_hours": 96, "time_stop_min_gain": 1.0}
RUNNER = {"trail_start_r": 1.0, "trail_atr": [[0.0, 3.5], [0.10, 4.5], [0.25, 5.5]], "time_stop_hours": 168,
          "time_stop_min_gain": 0.0}
BASE = {"chart": 60, "lvl_swing": 3, "lvl_look": 60, "lvl_rally": 0.03, "lvl_recent": 12, "lvl_vol": 1.5,
        "use_btc_filter": False, "stop_atr": 2.5, "stop_min": 0.01, "stop_max": 0.10}


def grid():
    out = []
    for mode, n, title in PATTERNS:
        ex = RUNNER if mode in ("neckline", "break") else BOUNCE
        for lc, lname in LINE_CHARTS:
            for tol in TOLS:
                for side in ("long", "short"):
                    st = {**BASE, **ex, "lvl_mode": mode, "lvl_touches": n, "lvl_tol": tol}
                    if mode == "neckline":
                        st["lvl_recent"] = 24
                    if lc:
                        st["lvl_chart"] = lc
                    if side == "short":
                        st["side"] = "short"
                    vid = f"G-{mode}{n}-{lname}-{tol}-{side}"
                    out.append({"id": vid, "name": f"{'Short: ' if side == 'short' else ''}{title}, line on {lname} chart, "
                                f"{tol * 100:g}% touch", "family": "levels", "check_every": 15, "set": st,
                                "pattern": title, "side": side, "line": lname, "tol": tol})
    for name, ex in (("bounce", BOUNCE), ("runner", RUNNER)):          # yardsticks: random entries, same exits
        for side in ("long", "short"):
            st = {**BASE, **ex, "rand_pct": 0.0015, "rand_seed": 11}
            if side == "short":
                st["side"] = "short"
            out.append({"id": f"R-{name}-{side}", "name": f"Random entries, {name} exit, {side}", "family": "random",
                        "check_every": 15, "set": st, "pattern": f"random ({name} exit)", "side": side, "line": "—", "tol": None})
    return out


def summarize(rows):
    """Per pattern and side: in how many of its 9 line placements it made money, and the median result."""
    by = {}
    for r in rows:
        if r["id"].startswith("G-"):
            by.setdefault((r["pattern"], r["side"]), []).append(r)
    out = []
    for (pat, side), rs in by.items():
        avgs = sorted(r["avg"] for r in rs)
        best = max(rs, key=lambda r: r["avg"])
        out.append({"pattern": pat, "side": side, "ways": len(rs), "won": sum(1 for r in rs if r["avg"] > 0),
                    "steady": sum(1 for r in rs if r["periods_won"] >= PERIODS - 1 and r["avg"] > 0),
                    "median": avgs[len(avgs) // 2], "best": best["id"], "best_avg": best["avg"]})
    return sorted(out, key=lambda x: (-x["won"], -x["median"]))


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1))
    pc = lambda v: "—" if v is None else f"{v:+.1f}%"
    pt = lambda v: "—" if v is None else f"{v:+.2f}%"
    lines = ["# Where is the real support or resistance line?", "",
             f"Run {out['at']}, 2 years ({out['from'][:10]} to {out['to'][:10]}) in four 6-month periods, each starting fresh, "
             "trading on the 1-hour chart. Every pattern drawn 18 ways (line on the 1-hour, 4-hour or daily chart; a touch "
             "within 0.5%, 1% or 2%; long and short), all set before testing (bot/lab/levelgrid.py). With 108 tries a few "
             "win by luck: a real edge wins in most of the ways its line can be drawn, not in one.", "",
             "## By pattern", "",
             "| Pattern | Side | Ways that made money | Steady (3+ of 4 periods) | Median per 6 months | Best way | Best per 6 months |",
             "|---|---|---|---|---|---|---|"]
    for s in out["summary"]:
        lines.append(f"| {s['pattern']} | {s['side']} | {s['won']} of {s['ways']} | {s['steady']} | {pc(s['median'])} | "
                     f"{s['best'][2:]} | {pc(s['best_avg'])} |")
    lines += ["", "## Yardsticks: random entries with the same exits", "",
              "| Yardstick | Per 6 months | Per trade | Trades |", "|---|---|---|---|"]
    for r in out["rows"]:
        if r["id"].startswith("R-"):
            lines.append(f"| {r['name']} | {pc(r['avg'])} | {pt(r['per_trade'])} | {r['trades']} |")
    lines += ["", "## Every way", "",
              "| Pattern | Side | Line on | Touch within | Per 6 months | Periods | Made money | Per trade | Trades | Coins | Bull / Bear / Sideways per trade |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted((r for r in out["rows"] if r["id"].startswith("G-")), key=lambda r: -r["avg"]):
        per = ", ".join(pc(x) for x in r["periods"])
        lines.append(f"| {r['pattern']} | {r['side']} | {r['line']} | {r['tol'] * 100:g}% | {pc(r['avg'])} | {per} | "
                     f"{r['periods_won']} of {PERIODS} | {pt(r['per_trade'])} | {r['trades']} | {r['coins_won']} of {r['coins_traded']} | "
                     f"{regime.cell(r['regimes'])} |")
    (folder / "README.md").write_text("\n".join(lines) + "\n")


def main():
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
    symbols = venue.lab_symbols(json.loads((ROOT / "state" / "universe.json").read_text())["symbols"])
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    md = market_data()
    fetch = lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf)
    # 60 extra days so the daily chart has its line from the first day
    bars = cache.bars(md, symbols, end - timedelta(days=DAYS + WARMUP_DAYS + 60), end, "15Min", fetch, 15)
    btc = cache.bars(md, ["BTC/USD"], end - timedelta(days=DAYS + 220), end, "15Min", fetch, 15).get("BTC/USD")
    reg = regime.daily(btc or bars.get("BTC/USD") or [])
    vs = grid()
    first = end - timedelta(days=DAYS)
    span = (end - first) / PERIODS
    res = []
    for k in range(PERIODS):
        p0, p1 = first + span * k, first + span * (k + 1)
        print(f"period {k + 1}: {p0.date()} to {p1.date()}, {len(vs)} strategies", flush=True)
        # daily lines need ~60 days of history before each period starts
        res.append(run_parallel(slice_bars(bars, p0 - timedelta(days=60), p1), base_p, vs, timeline=None,
                                candle=timedelta(minutes=15), warmup_days=60, states=reg))
    rows = []
    for v in vs:
        rr = [{x["id"]: x for x in pr["results"]}.get(v["id"]) or {} for pr in res]
        trs = [pr["trades"].get(v["id"], []) for pr in res]
        periods = [round(r.get("return_pct") or 0.0, 1) for r in rr]
        cw, ct = coins_won(trs)
        rows.append({"id": v["id"], "name": v["name"], "pattern": v["pattern"], "side": v["side"], "line": v["line"],
                     "tol": v["tol"], "periods": periods, "avg": round(sum(periods) / PERIODS, 1),
                     "periods_won": sum(1 for x in periods if x > 0), "trades": sum(r.get("closed") or 0 for r in rr),
                     "per_trade": per_trade(sum(trs, [])), "coins_won": cw, "coins_traded": ct,
                     "regimes": regime.by_regime(trs, reg), "set": v["set"]})
    out = {"at": iso(datetime.now(timezone.utc)), "from": iso(first), "to": iso(end), "rows": rows, "summary": summarize(rows)}
    write(out, ROOT / "lab" / "levelgrid")
    for s in out["summary"]:
        print(f"{s['pattern']:18} {s['side']:5} made money in {s['won']} of {s['ways']} ways, median {s['median']:+.1f}%", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
