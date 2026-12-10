"""The deep check (2026-12-09). Grok showed that the 11 AM short, which made money in every period of our 2-year
check, lost badly over 2020-2024: two years can be one kind of market. So the finalists (strategies the 2-year check
found with a real entry edge, plus any named with --ids) are replayed on every year of 15-minute Coinbase prices since
2020, one year at a time and starting fresh each year, next to random entries with the same exit. A strategy that only
wins in the years Bitcoin fell (or rose) fits a kind of market; one that wins in most years, whatever Bitcoin did, lasts.

  python -m bot.lab.deepcheck              finalists from lab/longcheck/results.json
  python -m bot.lab.deepcheck --ids UC4~exit,G5@4h
"""
import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot.data import market_data
from bot.lab.backtest import WARMUP_DAYS, fetch_history, run_parallel
from bot.lab.engine import iso, parse
from bot.lab.longcheck import chart_versions, per_trade, slice_bars, twins
from bot.lab.variants import load
from bot.lab import regime

ROOT = Path(__file__).resolve().parents[2]
START = datetime(2020, 1, 1, tzinfo=timezone.utc)
# coins with the longest Coinbase history (the others join the year they were listed). Today's survivors only: coins
# that died along the way are missing, which flatters old years a little.
OLD_COINS = ["BTC/USD", "ETH/USD", "SOL/USD", "XRP/USD", "DOGE/USD", "LTC/USD", "BCH/USD", "LINK/USD", "ADA/USD",
             "AVAX/USD", "DOT/USD", "AAVE/USD", "UNI/USD", "XTZ/USD"]
MIN_TRADES = 5                  # a year with fewer trades counts as sat out


def finalists(lab, ids=None):
    """The strategies to check: --ids, or those whose entry beat random entries in the latest 2-year check."""
    pool = {s["id"]: s for s in load()["strategies"]}
    pool.update({v["id"]: v for v in chart_versions(list(pool.values()))})     # S1@1h, S1@4h
    try:
        pool.update({s["id"]: s for s in json.loads((lab / "longcheck" / "rescued.json").read_text())})
        lc = json.loads((lab / "longcheck" / "results.json").read_text())
    except (OSError, ValueError):
        lc = {}
    n2y = {r["id"]: r.get("closed") for r in lc.get("results", []) + lc.get("rescue", [])}
    want = ids or [e["id"] for e in lc.get("edge_check", []) if "the entry adds" in e.get("verdict", "")]
    return [(pool[i], n2y.get(i) or 100) for i in want if i in pool]


def years(start, end):
    out, y = [], start.year
    while datetime(y, 1, 1, tzinfo=timezone.utc) < end:
        a = max(start, datetime(y, 1, 1, tzinfo=timezone.utc))
        b = min(end, datetime(y + 1, 1, 1, tzinfo=timezone.utc))
        if (b - a).days >= 60:
            out.append((y, a, b))
        y += 1
    return out


def btc_change(rows, a, b):
    xs = [r["c"] for r in rows if a.strftime("%Y-%m-%dT%H:%M:%SZ") <= r["t"] < b.strftime("%Y-%m-%dT%H:%M:%SZ")]
    return round((xs[-1] / xs[0] - 1) * 100, 1) if len(xs) > 1 else None


def verdict(yrs):
    """yrs: [{"ret", "n", "own", "rand", "btc"}] per year."""
    act = [y for y in yrs if y["n"] >= MIN_TRADES]
    if len(act) < 3:
        return "too few years with trades to judge"
    won = [y for y in act if y["ret"] > 0]
    beat = sum(1 for y in act if y["own"] is not None and y["rand"] is not None and y["own"] > y["rand"])
    up = [y for y in act if (y["btc"] or 0) > 0]
    down = [y for y in act if (y["btc"] or 0) <= 0]
    w_up, w_down = sum(1 for y in up if y["ret"] > 0), sum(1 for y in down if y["ret"] > 0)
    mood = f"made money in {w_up} of {len(up)} years Bitcoin rose and {w_down} of {len(down)} years it fell"
    if len(won) >= len(act) - 1 and beat >= len(act) - 1:
        return f"lasts: made money in {len(won)} of {len(act)} years and beat random entries in {beat}; {mood}"
    if len(won) <= len(act) / 2:
        return f"doesn't last: made money in only {len(won)} of {len(act)} years, beat random entries in {beat}; {mood}"
    return f"fits some markets only: made money in {len(won)} of {len(act)} years, beat random entries in {beat}; {mood}"


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1))
    pc = lambda v: "—" if v is None else f"{v:+.1f}%"
    pt = lambda v: "—" if v is None else f"{v:+.2f}%"
    lines = ["# Deep check: does the edge last since 2020?", "",
             f"Run {out['at']} (code {out.get('commit', '?')}). The finalists (strategies whose entry beat random entries "
             "with the same exit in the 2-year check) replayed year by year on 15-minute Coinbase prices since "
             f"{out['from'][:10]}, starting fresh each year, next to random entries with the same exit. Coins: "
             f"{', '.join(out['coins'])} (a strategy with its own coin list uses only those; coins join the year they "
             "were listed; coins that died are missing, which flatters old years a little). A year with fewer than "
             f"{MIN_TRADES} trades counts as sat out. Lasts = made money in all active years but one and beat random "
             "entries in all but one. Two years can be one kind of market; this is the test for that.", ""]
    hdr = " | ".join(str(y) for y in out["years"])
    lines += [f"Bitcoin each year: " + ", ".join(f"{y}: {pc(b)}" for y, b in zip(out["years"], out["btc"])), "",
              f"| Strategy | {hdr} | Verdict |", "|---" * (len(out["years"]) + 2) + "|"]
    for r in out["rows"]:
        cells = " | ".join(f"{pc(y['ret'])} ({y['n']}) · {pt(y['own'])} vs {pt(y['rand'])}" for y in r["years"])
        lines.append(f"| {r['id']}. {r['name'][:60]} | {cells} | {r['verdict']} |")
    lines += ["", "Each cell: the year's return (trades) · per trade vs random entries with the same exit, after costs.", "",
              "## Bull, bear and sideways markets", "",
              "Per trade after costs (trades), by the market's state the day the trade was opened (bot/lab/regime.py; the "
              "first 200 days of history have no state).", "", "| Strategy | Bull / Bear / Sideways | Note |", "|---|---|---|"]
    lines += [f"| {r['id']}. {r['name'][:60]} | {regime.cell(r['regimes'])} | {r['regime_note']} |" for r in out["rows"]
              if r.get("regimes")]
    lines.append("")
    (folder / "README.md").write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="")
    a = ap.parse_args()
    lab = ROOT / "lab"
    cands = finalists(lab, [x for x in a.ids.split(",") if x] or None)
    if not cands:
        print("no finalists to check", flush=True)
        return 0
    coins = sorted(set(OLD_COINS) | {c for s, _ in cands for c in (s.get("set", {}).get("coins") or [])})
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    from bot.lab import cache
    md = market_data()
    print(f"deep check of {', '.join(s['id'] for s, _ in cands)} since {START.date()}", flush=True)
    bars = cache.bars(md, coins, START - timedelta(days=WARMUP_DAYS + 2), end, "15Min",
                      lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf), 15)
    strats = [s for s, _ in cands]
    tw = [t for s, n in cands for t in twins({**s, "family": s["family"]}, n / 2, len(coins), 365)
          if t["family"] == "random"]                 # random entries with the same exit (hours are the 2-year check's job)
    yrs = years(START + timedelta(days=WARMUP_DAYS), end)
    btc_long = cache.bars(md, ["BTC/USD"], START - timedelta(days=WARMUP_DAYS + 212), end, "15Min",
                          lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf), 15).get("BTC/USD")
    reg = regime.daily(btc_long or bars.get("BTC/USD") or [])
    res = []
    for y, y0, y1 in yrs:
        print(f"year {y}", flush=True)
        res.append(run_parallel(slice_bars(bars, y0 - timedelta(days=WARMUP_DAYS), y1), base_p, strats + tw,
                                timeline=None, candle=timedelta(minutes=15), warmup_days=WARMUP_DAYS))
    btc = [btc_change(bars.get("BTC/USD") or [], y0, y1) for _, y0, y1 in yrs]
    rows = []
    for s in strats:
        per = []
        for (y, _, _), pr, b in zip(yrs, res, btc):
            r = {x["id"]: x for x in pr["results"]}.get(s["id"]) or {}
            per.append({"year": y, "ret": round(r.get("return_pct") or 0.0, 1), "n": r.get("closed") or 0,
                        "pf": r.get("profit_factor"), "own": per_trade(pr["trades"].get(s["id"], [])),
                        "rand": per_trade(pr["trades"].get(f"{s['id']}~random", [])), "btc": b})
        br = regime.by_regime([pr["trades"].get(s["id"], []) for pr in res], reg)
        rows.append({"id": s["id"], "name": s["name"], "years": per, "verdict": verdict(per), "regimes": br,
                     "regime_note": regime.summary(br)})
        print(f"  {s['id']}: {rows[-1]['verdict']}", flush=True)
    try:
        import subprocess
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    except OSError:
        commit = "?"
    out = {"at": iso(datetime.now(timezone.utc)), "from": iso(yrs[0][1]), "to": iso(end), "coins": coins,
           "years": [y for y, _, _ in yrs], "btc": btc, "rows": rows, "commit": commit}
    write(out, lab / "deepcheck")
    return 0


if __name__ == "__main__":
    sys.exit(main())
