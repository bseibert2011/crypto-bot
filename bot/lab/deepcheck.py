"""The deep check (2026-12-09; market context and every holds-up strategy since 2026-12-10). Grok showed that the 11 AM short, which made money in every period of our 2-year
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
from bot.lab.longcheck import (CONTROLS, H48, TWIN_MIN, chart_versions, closed_n, coin_days, gate_samples, has_gate,
                                per_trade, slice_bars, slow_entry_real, tradable, twin_looks, twins, unjudgeable)
from bot.lab.variants import load
from bot.lab import context, hedge, regime

ROOT = Path(__file__).resolve().parents[2]
START = datetime(2020, 1, 1, tzinfo=timezone.utc)
# coins with the longest Coinbase history (the others join the year they were listed). Today's survivors only: coins
# that died along the way are missing, which flatters old years a little.
OLD_COINS = ["BTC/USD", "ETH/USD", "SOL/USD", "XRP/USD", "DOGE/USD", "LTC/USD", "BCH/USD", "LINK/USD", "ADA/USD",
             "AVAX/USD", "DOT/USD", "AAVE/USD", "UNI/USD", "XTZ/USD"]
MIN_TRADES = 5                  # a year with fewer trades counts as sat out
# Market context the deep check can rebuild since 2020 from daily candles and Fear & Greed: ret3/7/30, rank7, ma50,
# dhigh20, dlow20, vol_d, btc_regime, fng. Not: funding and premium (Hyperliquid, from 2023), open interest (no free
# history), stock market (Yahoo hourly bars go back 2 years). Before 2026-12-10 the deep check ran with no context at
# all, so every strategy that reads it (flush bounce, market moods, "when" conditions) never fired (idea panel).
NO_DEEP = {"funding", "premium", "oi_chg", "oi_2h", "oi_24h", *context.STOCK_KEYS}
FAMILY_NEEDS = {"crowded_fade": "funding", "stocks_follow": "ndx_day"}
# P12120101 (frozen 2026-12-12): the two declared tries, Bitcoin's move taken out, against random longs held the same
# way (Y~H48). The S120734 entry is W121103 without its VIX gate (W121103~H48 runs here as W121103~H48~no-vix_day).
HEDGE_TRIES = ("W121103~H48~no-vix_day", "RV261211108~H48")
HEDGE_YARD = "Y~H48"
HEDGE_BASES = ("W121103", "RV261211108", "Y")      # their H48 versions always run (unless --ids names others)


def cant_deepcheck(s):
    """Why the deep check can't judge a strategy (None if it can): it needs history that doesn't go back to 2020."""
    why = unjudgeable(s)
    if why:
        return why
    st = s.get("set") or {}
    need = {c[0] for c in (st.get("conds") or []) + (st.get("when") or [])}
    if s.get("family") in FAMILY_NEEDS:
        need.add(FAMILY_NEEDS[s["family"]])
    miss = sorted(need & NO_DEEP)
    return (f"needs {', '.join(miss)} history (funding only from 2023, stock market 2 years, open interest none)"
            if miss else None)


def without_gate(s):
    """A strategy kept from the deep check only by a "when" condition on missing history: the same strategy without
    that condition (so at least the entry and exit can be judged since 2020), or None."""
    st = s.get("set") or {}
    if unjudgeable(s) or s.get("family") in FAMILY_NEEDS or any(c[0] in NO_DEEP for c in st.get("conds") or []):
        return None
    drop = [c for c in st.get("when") or [] if c[0] in NO_DEEP]
    if not drop:
        return None
    keep = [c for c in st["when"] if c[0] not in NO_DEEP]
    names = sorted({c[0] for c in drop})
    return {**s, "id": f"{s['id']}~no-{'-'.join(names)}", "name": f"{s['name']} · without its {', '.join(names)} condition",
            "set": {**st, "when": keep}}


def deep_timeline(md, coins, bars15, start, end, log=print):
    """Daily numbers and Fear & Greed since before `start`. Timeline only uses days finished before each moment, so
    nothing peeks ahead. Daily candles from Coinbase, else built from the 15-minute ones."""
    daily = {}
    try:
        daily = md.bars(coins, "1Day", start - timedelta(days=400), end) or {}
    except Exception as e:                   # noqa: BLE001
        log(f"daily candles failed ({e}); built from 15-minute ones")
    from bot.lab.engine import aggregate
    for s, v in (bars15 or {}).items():
        if not daily.get(s) and v:
            daily[s] = [{k: b[k] for k in ("t", "o", "h", "l", "c", "v")} for b in aggregate(v, 1440)]
    try:
        fng = context.Sources(hl=object()).fear_greed()       # alternative.me, daily since 2018, no key
    except Exception:                        # noqa: BLE001
        fng = []
    log(f"context: daily candles for {sum(1 for v in daily.values() if v)} coins, {len(fng)} Fear & Greed days")
    return context.Timeline(fng=fng, daily=daily)


def longcheck_source(lab):
    """Which 2-year check run the finalists came from (on a push both checks start together, so the deep check may
    read the previous run)."""
    try:
        lc = json.loads((lab / "longcheck" / "results.json").read_text())
        return {"at": lc.get("at"), "commit": lc.get("commit")}
    except (OSError, ValueError):
        return {}


def finalists(lab, ids=None):
    """The strategies to check: --ids, or those of the latest 2-year check whose entry beat random entries, that
    hold up, or that were rescued (idea panel 2026-12-10: the only strategy that held up wasn't deep-checked)."""
    pool = {s["id"]: s for s in load()["strategies"]}
    pool.update({v["id"]: v for v in chart_versions(list(pool.values()))})     # S1@1h, S1@4h
    try:
        pool.update({s["id"]: s for s in json.loads((lab / "longcheck" / "rescued.json").read_text())})
        lc = json.loads((lab / "longcheck" / "results.json").read_text())
    except (OSError, ValueError):
        lc = {}
    n2y = {r["id"]: r.get("closed") for r in lc.get("results", []) + lc.get("rescue", [])}
    pool.update({x["id"]: x["strategy"] for x in lc.get("rescue", []) if x.get("rescued") and x.get("strategy")})
    edge = [e["id"] for e in lc.get("edge_check", []) if "the entry adds" in e.get("verdict", "")]
    edge += [x["id"] for x in load()["strategies"] if x.get("deep_check") and x.get("status") == "active"]   # asked for by name
    held = [r["id"] for r in lc.get("results", []) if r.get("holds_up") and r["id"] not in CONTROLS]
    resc = [x["id"] for x in lc.get("rescue", []) if x.get("rescued")]
    slow = []                     # entries whose 48-hour version beat random entries in every period (P12100101)
    for x in lc.get("slow_exit", []):
        if slow_entry_real(x) and x["id"] in pool:
            pool[f"{x['id']}~H48"] = slow_version(pool[x["id"]])
            n2y[f"{x['id']}~H48"] = x.get("trades")
            slow.append(f"{x['id']}~H48")
    hedged = []                   # P12120101's tries and their yardstick, whatever the 2-year check found
    for b in HEDGE_BASES if any(b in pool for b in HEDGE_BASES[:-1]) else ():
        if b in pool and f"{b}~H48" not in pool:
            pool[f"{b}~H48"] = slow_version(pool[b])
            n2y[f"{b}~H48"] = next((x.get("trades") for x in lc.get("slow_exit", []) if x["id"] == b), None)
        if b in pool:
            hedged.append(f"{b}~H48")
    want = ids or list(dict.fromkeys(edge + held + resc + slow + hedged))
    return [(pool[i], n2y.get(i) or 100) for i in want if i in pool]


def slow_version(s):
    """The 2-year check's H48 version of a strategy (same settings as longcheck.slow_exit_versions)."""
    from bot.lab.variants import params_for
    p = params_for(s, json.loads((ROOT / "config" / "params.json").read_text()))
    return {**s, "id": f"{s['id']}~H48", "name": f"{s['name']} · held 48 h, fixed 8% stop", "slow_of": s["id"],
            "set": {**s.get("set", {}), **H48, "position_pct": round(p["position_pct"] / 2, 4),
                    "max_positions": int(p["max_positions"]) * 2}}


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


def verdict(yrs, chosen=None):
    """yrs: [{"year", "ret", "n", "own", "rand", "rand_n", "btc"}] per year. A year whose random twin closed fewer than
    TWIN_MIN trades isn't judged for "beats random" (rand_n missing: judged). chosen: the strategy's "chosen_on"
    window; years overlapping it are marked "in_sample" and left out (panel G1, 2026-12-11)."""
    if chosen and chosen.get("from") and chosen.get("to"):
        for y in yrs:
            y["in_sample"] = str(y["year"]) <= chosen["to"][:4] and str(y["year"]) >= chosen["from"][:4]
        n_in = sum(1 for y in yrs if y["in_sample"])
        yrs = [y for y in yrs if not y["in_sample"]]
        if len(yrs) < 2:
            return f"in-sample: forward test only (picked on {chosen['from']} to {chosen['to']}, {n_in} years in it)"
    if yrs and all(y["n"] == 0 for y in yrs) and any(y.get("rand") is not None for y in yrs):
        return "never fired here while its random twin traded: missing data or context in this test, not a result"
    act = [y for y in yrs if y["n"] >= MIN_TRADES]
    if len(act) < 3:
        return "too few years with trades to judge"
    won = [y for y in act if y["ret"] > 0]
    judged = [y for y in act if y["own"] is not None and y["rand"] is not None and y.get("rand_n", TWIN_MIN) >= TWIN_MIN]
    beat = sum(1 for y in judged if y["own"] > y["rand"])
    nj = "" if len(judged) == len(act) else f" (of {len(judged)} years with {TWIN_MIN}+ random trades)"
    up = [y for y in act if (y["btc"] or 0) > 0]
    down = [y for y in act if (y["btc"] or 0) <= 0]
    w_up, w_down = sum(1 for y in up if y["ret"] > 0), sum(1 for y in down if y["ret"] > 0)
    mood = f"made money in {w_up} of {len(up)} years Bitcoin rose and {w_down} of {len(down)} years it fell"
    if len(won) >= len(act) - 1 and len(judged) >= 2 and beat >= len(judged) - 1:
        return f"lasts: made money in {len(won)} of {len(act)} years and beat random entries in {beat}{nj}; {mood}"
    if len(won) <= len(act) / 2:
        return f"doesn't last: made money in only {len(won)} of {len(act)} years, beat random entries in {beat}{nj}; {mood}"
    return f"fits some markets only: made money in {len(won)} of {len(act)} years, beat random entries in {beat}{nj}; {mood}"


def hedge_table(strats, res, years_, prices):
    """P12120101 (frozen 2026-12-12): the declared tries and Y~H48, Bitcoin's move taken out of every trade
    (bot/lab/hedge.py): per year hedged mean a trade, day-clustered t and trades, and the verdict on 2020-2024 only.
    Per-trade rows stay in memory; only these summaries are saved."""
    ids = [s["id"] for s in strats if s["id"] in HEDGE_TRIES + (HEDGE_YARD,)]
    by = {i: {y: hedge.rows(pr["trades"].get(i, []), prices) for y, pr in zip(years_, res)} for i in ids}
    names = {s["id"]: s["name"] for s in strats}
    out = []
    for i in sorted(ids, key=lambda i: (i == HEDGE_YARD, i)):
        judged = [r for y in hedge.JUDGED_YEARS for r in by[i].get(y, [])]
        row = {"id": i, "name": names[i], "years": [{"year": y, **hedge.summary(by[i][y])} for y in years_],
               "judged": hedge.summary(judged)}
        if i == HEDGE_YARD:
            row["verdict"] = "yardstick (random longs held 48 h)"
        else:
            row["verdict"], row["checks"] = hedge.momentum_verdict(by[i], by.get(HEDGE_YARD, {}))
        out.append(row)
    return out


def hedge_lines(rows):
    """README section for hedge_table()."""
    if not rows:
        return []
    pc = lambda v: "—" if v is None else f"{v:+.2f}%"
    yrs = [y["year"] for y in rows[0]["years"]]
    lines = ["", "## Momentum longs with Bitcoin's move taken out (idea P12120101)", "",
             "The two declared tries (the S120734 entry, i.e. W121103 without its VIX gate, and RV261211108's volume spike, "
             "both held 48 hours) and random longs held the same way (Y~H48), as if each trade had been hedged with "
             "Bitcoin: hedged % = trade % - beta x Bitcoin's % over the same hold - 0.2% x beta (the Bitcoin leg's cost); "
             "beta = the coin's 30-day beta to Bitcoin from daily returns before the entry day (20+ days, else 1.0), "
             "clipped to 0.5-1.5. Bitcoin's own trades are left out (hedged with itself only the cost would remain). "
             "Rule frozen 2026-12-12 before any hedged number was seen (lab/panel/ideas.json), judged on "
             f"{hedge.JUDGED_YEARS[0]}-{hedge.JUDGED_YEARS[-1]} only ({', '.join(str(y) for y in yrs if y not in hedge.JUDGED_YEARS)} "
             "shown for information: H48 and W121103 were picked there). Passes only with all of: hedged > 0 in 4 of 5 "
             f"years; beats hedged Y~H48 by +{hedge.YARD_EDGE:.2f}% a trade in 4 of 5 years (a year where Y~H48 made under "
             f"{hedge.YARD_MIN} trades is not a beat); still > 0 a trade with its best year's trades removed; day-clustered "
             f"t {hedge.MIN_T}+ (trades clustered by UTC entry day); {hedge.MIN_N}+ trades.", "",
             f"| Strategy | {' | '.join(str(y) for y in yrs)} | {hedge.JUDGED_YEARS[0]}-{hedge.JUDGED_YEARS[-1]}: hedged / before / t / trades | Verdict |",
             "|---" * (len(yrs) + 3) + "|"]
    for r in rows:
        cells = " | ".join(f"{pc(y['hedged'])} ({y['n']}{'' if y['year'] in hedge.JUDGED_YEARS else ', info'})" for y in r["years"])
        j = r["judged"]
        lines.append(f"| {r['id']}. {r['name'][:60]} | {cells} | {pc(j['hedged'])} / {pc(j['trade'])} / "
                     f"{'—' if j['t'] is None else j['t']} / {j['n']} | {r['verdict']} |")
    lines += ["", "Each year: hedged mean a trade after costs (trades, Bitcoin's own left out)."]
    return lines


def write(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(out, indent=1))
    pc = lambda v: "—" if v is None else f"{v:+.1f}%"
    pt = lambda v: "—" if v is None else f"{v:+.2f}%"
    lines = ["# Deep check: does the edge last since 2020?", "",
             f"Run {out['at']} (code {out.get('commit', '?')}). The finalists (strategies of the 2-year check that hold "
             "up, were rescued, or whose entry beat random entries with the same exit) replayed year by year on 15-minute Coinbase prices since "
             f"{out['from'][:10]}, starting fresh each year, next to random entries with the same exit. Coins: "
             f"{', '.join(out.get('listed_coins') or out['coins'])} (with a Coinbase perpetual; "
             f"{', '.join(sorted(set(out['coins']) - set(out.get('listed_coins') or out['coins']))) or 'none'} watched "
             "for market context only; a strategy with its own coin list uses only those; coins join the year they "
             "were listed; coins that died are missing, which flatters old years a little). A year with fewer than "
             f"{MIN_TRADES} trades counts as sat out. Lasts = made money in all active years but one and beat random "
             "entries in all but one. Two years can be one kind of market; this is the test for that.", ""]
    hdr = " | ".join(str(y) for y in out["years"])
    lines += [f"Bitcoin each year: " + ", ".join(f"{y}: {pc(b)}" for y, b in zip(out["years"], out["btc"])), "",
              f"| Strategy | {hdr} | Verdict |", "|---" * (len(out["years"]) + 2) + "|"]
    for r in out["rows"]:
        cells = " | ".join(f"{pc(y['ret'])} ({y['n']}) · {pt(y['own'])} vs {pt(y['rand'])}"
                           + ("" if y.get("rand_n") is None else f" ({y['rand_n']}{'' if y['rand_n'] >= TWIN_MIN else ', not judged'})")
                           + (" in-sample" if y.get("in_sample") else "") for y in r["years"])
        lines.append(f"| {r['id']}. {r['name'][:60]} | {cells} | {r['verdict']} |")
    lines += ["", "Each cell: the year's return (trades) · per trade vs random entries with the same exit, after costs "
              f"(random trades; under {TWIN_MIN}: not judged for beating random). In-sample: the year overlaps the data the "
              "strategy was picked on (its chosen_on), left out of the verdict.", "",
              "## Bull, bear and sideways markets", "",
              "Per trade after costs (trades), by the market's state the day the trade was opened (bot/lab/regime.py; the "
              "first 200 days of history have no state).", "", "| Strategy | Bull / Bear / Sideways | Note |", "|---|---|---|"]
    lines += [f"| {r['id']}. {r['name'][:60]} | {regime.cell(r['regimes'])} | {r['regime_note']} |" for r in out["rows"]
              if r.get("regimes")]
    if out.get("not_checked"):
        lines += ["", "Can't be deep-checked (not failed): " + "; ".join(f"{x['id']} ({x['why']})" for x in out["not_checked"]) + "."]
    lines += hedge_lines(out.get("hedged") or [])
    lc = out.get("longcheck") or {}
    lines += ["", f"Finalists from the 2-year check run of {lc.get('at') or 'unknown'} (code {lc.get('commit') or '?'}). Market "
              "context: daily trends and Fear & Greed rebuilt since 2019 (no funding, stock market or open interest)."]
    lines.append("")
    (folder / "README.md").write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="")
    a = ap.parse_args()
    lab = ROOT / "lab"
    cands = finalists(lab, [x for x in a.ids.split(",") if x] or None)
    skipped = [(s, cant_deepcheck(s)) for s, _ in cands if cant_deepcheck(s)]
    gateless = [(without_gate(s), n) for s, n in cands if cant_deepcheck(s) and without_gate(s)]
    cands = [(s, n) for s, n in cands if not cant_deepcheck(s)] + [(g, n) for g, n in gateless if not cant_deepcheck(g)]
    for s, why in skipped:
        print(f"  can't deep-check {s['id']}: {why}", flush=True)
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
    yrs = years(START + timedelta(days=WARMUP_DAYS), end)
    days_by = coin_days(bars, yrs[0][1], end)
    span = sum((y1 - y0).days for _, y0, y1 in yrs) / 365
    # random entries with the same exit (hours are the 2-year check's job): its 2-year trades / 2 a year, spread over the
    # looks the engine really gives it (15-minute steps, coins with a perpetual, its market states; panel G4)
    btc_long = cache.bars(md, ["BTC/USD"], START - timedelta(days=WARMUP_DAYS + 212), end, "15Min",
                          lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf), 15).get("BTC/USD")
    reg = regime.daily(btc_long or bars.get("BTC/USD") or [])
    tl = deep_timeline(md, coins, bars, START, end, log=lambda m: print(m, flush=True))
    gs = None                     # how often each "when"/mood gate is open, for the twins' rate (panel 2026-12-12)
    if any(has_gate(s) for s, _ in cands):
        gs = gate_samples(bars, tl, yrs[0][1], end, sorted({s.get("set", {}).get("chart", 15) for s, _ in cands if has_gate(s)}))
    tw = [t for s, n in cands if s.get("family") != "random"           # random entries (Y~H48) need no random twin
          for t in twins(s, n / 2 * span, looks=twin_looks(s, days_by, reg, base_p, gs)) if t["family"] == "random"]
    res = []
    for y, y0, y1 in yrs:
        print(f"year {y}", flush=True)
        res.append(run_parallel(slice_bars(bars, y0 - timedelta(days=WARMUP_DAYS), y1), base_p, strats + tw,
                                timeline=tl, candle=timedelta(minutes=15), warmup_days=WARMUP_DAYS, states=reg))
    btc = [btc_change(bars.get("BTC/USD") or [], y0, y1) for _, y0, y1 in yrs]
    rows = []
    for s in strats:
        per = []
        for (y, _, _), pr, b in zip(yrs, res, btc):
            r = {x["id"]: x for x in pr["results"]}.get(s["id"]) or {}
            per.append({"year": y, "ret": round(r.get("return_pct") or 0.0, 1), "n": r.get("closed") or 0,
                        "pf": r.get("profit_factor"), "own": per_trade(pr["trades"].get(s["id"], [])),
                        "rand": per_trade(pr["trades"].get(f"{s['id']}~random", [])),
                        "rand_n": closed_n(pr["trades"].get(f"{s['id']}~random", [])), "btc": b})
        br = regime.by_regime([pr["trades"].get(s["id"], []) for pr in res], reg)
        v = "random entries: the yardstick, not judged" if s.get("family") == "random" else verdict(per, s.get("chosen_on"))
        rows.append({"id": s["id"], "name": s["name"], "years": per, "verdict": v, "regimes": br,
                     "regime_note": regime.summary(br)})
        print(f"  {s['id']}: {rows[-1]['verdict']}", flush=True)
    hedged = hedge_table(strats, res, [y for y, _, _ in yrs], hedge.Prices(bars))
    try:
        import subprocess
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    except OSError:
        commit = "?"
    out = {"at": iso(datetime.now(timezone.utc)), "from": iso(yrs[0][1]), "to": iso(end), "coins": coins,
           "listed_coins": tradable({"id": "_", "set": {}}, coins, base_p),
           "years": [y for y, _, _ in yrs], "btc": btc, "rows": rows, "commit": commit,
           "longcheck": longcheck_source(lab), "hedged": hedged,
           "not_checked": [{"id": s["id"], "name": s["name"], "why": why} for s, why in skipped]}
    write(out, lab / "deepcheck")
    return 0


if __name__ == "__main__":
    sys.exit(main())
