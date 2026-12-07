"""Compare Alpaca's and Coinbase's prices for every coin in the bot's universe, and prove the Coinbase connection
works end to end (all candle sizes and live quotes). Runs on GitHub (workflow "data check").

    python -m bot.datacheck

Writes lab/data-check.md (plain English) and lab/data-check.json.
"""
import json
import statistics
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot.coinbase import CoinbaseData
from bot.data import AlpacaData

ROOT = Path(__file__).resolve().parent.parent


def main():
    now = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    syms = json.loads((ROOT / "state" / "universe.json").read_text())["symbols"]
    al, cb = AlpacaData(), CoinbaseData()
    listed = cb.products()
    start = now - timedelta(days=2)
    a15, c15 = al.bars(syms, "15Min", start, now), cb.bars(syms, "15Min", start, now)
    aq, cq = al.latest_quotes(syms), cb.latest_quotes(syms)
    rows = []
    for s in syms:
        a = {b["t"]: b for b in a15.get(s, [])}
        c = {b["t"]: b for b in c15.get(s, [])}
        both = sorted(set(a) & set(c))
        diffs = [abs(a[t]["c"] / c[t]["c"] - 1) * 100 for t in both if c[t]["c"]]
        avol = sum(b["v"] * b["c"] for b in a.values())
        cvol = sum(b["v"] * b["c"] for b in c.values())
        q1, q2 = aq.get(s) or {}, cq.get(s) or {}
        mid = lambda q: (q["ap"] + q["bp"]) / 2 if q.get("ap") and q.get("bp") else None
        rows.append({
            "symbol": s, "on_coinbase": s in listed,
            "candles_alpaca": len(a), "candles_coinbase": len(c),
            "zero_volume_alpaca": sum(1 for b in a.values() if not b["v"]),
            "zero_volume_coinbase": sum(1 for b in c.values() if not b["v"]),
            "close_diff_median_pct": round(statistics.median(diffs), 3) if diffs else None,
            "close_diff_max_pct": round(max(diffs), 3) if diffs else None,
            "dollar_volume_2d_alpaca": round(avol), "dollar_volume_2d_coinbase": round(cvol),
            "quote_diff_pct": round(abs(mid(q1) / mid(q2) - 1) * 100, 3) if mid(q1) and mid(q2) else None,
            "spread_alpaca_pct": round((q1["ap"] / q1["bp"] - 1) * 100, 3) if mid(q1) else None,
            "spread_coinbase_pct": round((q2["ap"] / q2["bp"] - 1) * 100, 3) if mid(q2) else None,
        })
    # every candle size and the 90-day style paging must work on Coinbase
    smoke = {}
    for tf, days in (("1Min", 0.05), ("5Min", 3), ("15Min", 2), ("1Hour", 10)):
        b = cb.bars(["BTC/USD"], tf, now - timedelta(days=days), now)["BTC/USD"]
        smoke[tf] = {"candles": len(b), "first": b[0]["t"] if b else None, "last": b[-1]["t"] if b else None}
    out = {"at": now.isoformat(), "coins": rows, "coinbase_smoke": smoke, "coinbase_calls": cb.calls,
           "universe_if_switched": cb.discover_universe()}
    (ROOT / "lab").mkdir(exist_ok=True)
    (ROOT / "lab" / "data-check.json").write_text(json.dumps(out, indent=1))
    fmt = lambda v, suf="": "—" if v is None else f"{v}{suf}"
    lines = [f"# Alpaca vs Coinbase prices ({now:%Y-%m-%d %H:%M} UTC, last 2 days of 15-minute candles)", "",
             "| Coin | On Coinbase | Candles A / C | Zero-volume A / C | Close diff median / max | $ volume 2d A / C | Quote diff | Spread A / C |",
             "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['symbol']} | {'yes' if r['on_coinbase'] else 'NO'} | {r['candles_alpaca']} / {r['candles_coinbase']} | "
                     f"{r['zero_volume_alpaca']} / {r['zero_volume_coinbase']} | {fmt(r['close_diff_median_pct'], '%')} / {fmt(r['close_diff_max_pct'], '%')} | "
                     f"${r['dollar_volume_2d_alpaca']:,} / ${r['dollar_volume_2d_coinbase']:,} | {fmt(r['quote_diff_pct'], '%')} | "
                     f"{fmt(r['spread_alpaca_pct'], '%')} / {fmt(r['spread_coinbase_pct'], '%')} |")
    lines += ["", f"Coinbase candle check (BTC): {json.dumps(smoke)}", "",
              f"Coins the bot would trade on Coinbase prices: {len(out['universe_if_switched'])} ({', '.join(out['universe_if_switched'])})", ""]
    (ROOT / "lab" / "data-check.md").write_text("\n".join(lines))
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
