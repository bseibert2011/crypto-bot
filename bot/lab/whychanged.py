"""What changed in 2025-26? (Brandon, 2026-12-10: "why was it so profitable in 2025-26 and not in other years?")

The 11 AM short (short Bitcoin, Ethereum, Solana or XRP after a 1% rise from 10 to 11 AM Eastern) lost in every year
from 2020 to 2024 and made money in 2025 and 2026, while momentum strategies did the opposite. This study measures the
market itself, year by year, on hourly candles built from Coinbase 15-minute prices since 2020:

  1. how big a 1% hour is: the typical hourly move each year (a 1% hour is ordinary in a wild year, rare in a calm one)
  2. what happens after a 1% rise, by hour of the day (Eastern): the average move over the next 4, 24 and 48 hours
     (before costs; negative = the rise faded, which is what the short needs)
  3. do moves continue or reverse in general: the link between one hour's move and the next 4 hours' (positive =
     moves continue, momentum works; negative = moves reverse, fading works)
  4. the hour after the US stock market opens (10-11 AM) vs all other hours, before and after the US spot Bitcoin
     funds started trading (January 11, 2024)
  5. weekdays vs weekends

Coinbase had no real XRP market from January 2021 to July 2023 (delisted); those months are left out.
Measures only, no trading: costs don't apply. Run on GitHub (lab-whychanged.yml).
"""
import json
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from bot.data import market_data
from bot.lab import cache
from bot.lab.backtest import fetch_history
from bot.lab.engine import aggregate, iso, parse

ROOT = Path(__file__).resolve().parents[2]
ET = ZoneInfo("America/New_York")
COINS = ["BTC/USD", "ETH/USD", "SOL/USD", "XRP/USD"]
START = datetime(2020, 1, 1, tzinfo=timezone.utc)
XRP_GAP = ("2021-01-01", "2023-08-01")
ETF_DAY = "2024-01-11"
RISE = 0.01


def hourly(rows15):
    return [{k: v for k, v in b.items() if k != "_end"} for b in aggregate(rows15, 60)]


def usable(sym, t):
    return not (sym == "XRP/USD" and XRP_GAP[0] <= t[:10] < XRP_GAP[1])


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def corr(xs, ys):
    n = len(xs)
    if n < 30:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    vx = sum((x - mx) ** 2 for x in xs)
    vy = sum((y - my) ** 2 for y in ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(vx * vy) if vx and vy else None


def study(h_by_coin):
    """h_by_coin: {sym: [hourly candles]}. Returns per-year measures."""
    per = {}
    for sym, hs in h_by_coin.items():
        closes = [h["c"] for h in hs]
        for i in range(1, len(hs) - 48):
            t = hs[i]["t"]
            if not usable(sym, t) or not usable(sym, hs[i + 48]["t"]):
                continue
            y = int(t[:4])
            d = per.setdefault(y, {"abs": [], "x": [], "y4": [], "rises": {}, "wk": {"weekday": [], "weekend": []},
                                   "open_hour": {"pre": [], "post": []}, "other": []})
            r = hs[i]["c"] / hs[i]["o"] - 1 if hs[i]["o"] else 0.0
            d["abs"].append(abs(r))
            nxt4 = closes[i + 4] / closes[i] - 1
            d["x"].append(r)
            d["y4"].append(nxt4)
            if r < RISE:
                continue
            et = parse(t).astimezone(ET)
            f = {"4h": closes[i + 4] / closes[i] - 1, "24h": closes[i + 24] / closes[i] - 1,
                 "48h": closes[i + 48] / closes[i] - 1}
            d["rises"].setdefault(et.hour, []).append(f)
            d["wk"]["weekend" if et.weekday() >= 5 else "weekday"].append(f["48h"])
            if et.hour == 10 and et.weekday() < 5:              # the candle from 10 to 11 AM, US trading days
                d["open_hour"]["post" if t[:10] >= ETF_DAY else "pre"].append(f["48h"])
            else:
                d["other"].append(f["48h"])
    out = {}
    for y, d in sorted(per.items()):
        srt = sorted(d["abs"])
        typical = srt[len(srt) // 2] if srt else None
        by_hour = {h: {"n": len(v), "4h": mean([x["4h"] for x in v]), "24h": mean([x["24h"] for x in v]),
                       "48h": mean([x["48h"] for x in v]), "down48": mean([1.0 if x["48h"] < 0 else 0.0 for x in v])}
                   for h, v in sorted(d["rises"].items())}
        allr = [x for v in d["rises"].values() for x in v]
        out[y] = {"typical_hour_move": typical, "rise_vs_typical": (RISE / typical) if typical else None,
                  "rises": len(allr), "after_rise_48h": mean([x["48h"] for x in allr]),
                  "after_rise_down48": mean([1.0 if x["48h"] < 0 else 0.0 for x in allr]),
                  "persistence_4h": corr(d["x"], d["y4"]), "by_hour": by_hour,
                  "open_hour_48h": mean(d["open_hour"]["pre"] + d["open_hour"]["post"]),
                  "open_hour_n": len(d["open_hour"]["pre"] + d["open_hour"]["post"]),
                  "other_hours_48h": mean(d["other"]),
                  "weekday_48h": mean(d["wk"]["weekday"]), "weekend_48h": mean(d["wk"]["weekend"])}
    return out


def write(res, btc_year, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps({"years": res, "btc": btc_year, "at": iso(datetime.now(timezone.utc))},
                                                    indent=1, default=str))
    pc = lambda v: "—" if v is None else f"{v * 100:+.2f}%"
    ys = sorted(res)
    lines = ["# What changed in 2025-26?", "",
             "Bitcoin, Ethereum, Solana and XRP on hourly candles since 2020 (bot/lab/whychanged.py). After a 1% rise in one "
             "hour: the average move over the next hours, before costs (negative = the rise faded, what the 11 AM short "
             "needs). XRP left out Jan 2021-Jul 2023 (no real Coinbase market).", "",
             "## The market, year by year", "",
             "| Year | Bitcoin | Typical hourly move | A 1% hour is | 1% rises | After a 1% rise, 48 h | Faded (down after 48 h) | Moves continue (+) or reverse (-), next 4 h |",
             "|---|---|---|---|---|---|---|---|"]
    for y in ys:
        r = res[y]
        lines.append(f"| {y} | {pc(btc_year.get(y))} | {pc(r['typical_hour_move'])} | "
                     f"{'—' if r['rise_vs_typical'] is None else format(r['rise_vs_typical'], '.1f') + 'x typical'} | {r['rises']} | "
                     f"{pc(r['after_rise_48h'])} | {'—' if r['after_rise_down48'] is None else format(r['after_rise_down48'] * 100, '.0f') + '%'} | "
                     f"{'—' if r['persistence_4h'] is None else format(r['persistence_4h'], '+.3f')} |")
    lines += ["", "## The 10-11 AM hour (US stock market's first full hour) vs every other hour", "",
              "After a 1% rise, the average move over the next 48 h. US spot Bitcoin funds started trading Jan 11, 2024.", "",
              "| Year | 10-11 AM, US trading days | Rises | All other hours | Weekdays | Weekends |", "|---|---|---|---|---|---|"]
    for y in ys:
        r = res[y]
        lines.append(f"| {y} | {pc(r['open_hour_48h'])} | {r['open_hour_n']} | {pc(r['other_hours_48h'])} | "
                     f"{pc(r['weekday_48h'])} | {pc(r['weekend_48h'])} |")
    lines += ["", "## After a 1% rise, by hour of the day (Eastern), next 48 h", "",
              "| Hour | " + " | ".join(str(y) for y in ys) + " |", "|---" * (len(ys) + 1) + "|"]
    for h in range(24):
        cells = []
        for y in ys:
            b = res[y]["by_hour"].get(h)
            cells.append("—" if not b or b["n"] < 5 else f"{pc(b['48h'])} ({b['n']})")
        lines.append(f"| {h:02d}:00 | " + " | ".join(cells) + " |")
    (folder / "README.md").write_text("\n".join(lines) + "\n")


def main():
    md = market_data()
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    fetch = lambda d, s, a0, e, tf: fetch_history(d, s, a0, e, timeframe=tf)
    bars = cache.bars(md, COINS, START - timedelta(days=3), end, "15Min", fetch, 15)
    h = {s: hourly(b) for s, b in bars.items() if b}
    res = study(h)
    btc = h.get("BTC/USD") or []
    btc_year = {}
    for y in res:
        xs = [b["c"] for b in btc if b["t"][:4] == str(y)]
        btc_year[y] = xs[-1] / xs[0] - 1 if len(xs) > 1 else None
    write(res, btc_year, ROOT / "lab" / "whychanged")
    for y, r in res.items():
        print(y, f"typical {r['typical_hour_move']:.4f}", f"after rise 48h {r['after_rise_48h']}", f"persist {r['persistence_4h']}",
              f"open hour {r['open_hour_48h']} ({r['open_hour_n']})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
