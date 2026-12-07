"""Watch every sale for 24 hours afterwards to learn whether it was a good exit.

The yardstick is the trade's own risk ("R"): how far its first stop was below the entry, kept between 3% and 15%.
  - "sold too early": after the sale the price climbed 1R above the sell price before it fell 1R below it.
    Holding on would have paid at least one more risk unit.
  - "good exit": the price fell 1R below the sell price first. Holding on would have lost, or the bot would have
    been stopped out anyway, even if it rose later.
  - "about right": neither happened within 24 hours.
If both happen inside the same candle we can't tell the order, so it counts as falling first (the cautious read).

Also records the most it went up (missed_pct) and down (dodged_pct) in those 24 hours, and where it ended.
Used by the contest bot (data/after_exit.csv), the live lab (lab/live/after_exit.csv) and the past-price test.
"""
import csv
from datetime import datetime, timedelta, timezone

WINDOW = timedelta(hours=24)
R_MIN, R_MAX, R_DEFAULT = 0.03, 0.15, 0.05
FIELDS = ["strategy", "ts", "symbol", "reason", "exit", "r_pct", "verdict", "missed_pct", "dodged_pct", "end_pct",
          "hours_to_high", "watched_hours", "done"]
TOO_EARLY, GOOD, ABOUT_RIGHT, WATCHING = "sold too early", "good exit", "about right", "watching"


def _t(ts):
    return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))


def risk_pct(sell):
    try:
        r = (float(sell["entry"]) - float(sell["first_stop"])) / float(sell["entry"])
    except (KeyError, TypeError, ValueError, ZeroDivisionError):
        r = R_DEFAULT
    return min(max(r, R_MIN), R_MAX)


def judge(sell, bars, now):
    """sell: a sell row (ts, symbol, price, entry, first_stop, reason). bars: candles of that coin, oldest first,
    any size. Only candles that start at or after the sale and inside the 24 hours count."""
    t0, exit_px = _t(sell["ts"]), float(sell["price"])
    end = t0 + WINDOW
    r = risk_pct(sell)
    up, down = exit_px * (1 + r), exit_px * (1 - r)
    hi = lo = last = exit_px
    hi_at, verdict, seen_to = t0, None, t0
    for b in bars:
        bt = _t(b["t"])
        if bt < t0 or bt >= end:
            continue
        h, l = float(b["h"]), float(b["l"])
        if verdict is None:
            if l <= down:
                verdict = GOOD
            elif h >= up:
                verdict = TOO_EARLY
        if h > hi:
            hi, hi_at = h, bt
        lo, last = min(lo, l), float(b["c"])
        seen_to = max(seen_to, bt)
    done = now >= end
    if verdict is None:
        verdict = ABOUT_RIGHT if done else WATCHING
    return {"strategy": sell.get("strategy", ""), "ts": sell["ts"], "symbol": sell["symbol"],
            "reason": sell.get("reason", ""), "exit": exit_px, "r_pct": round(r * 100, 2), "verdict": verdict,
            "missed_pct": round((hi / exit_px - 1) * 100, 2), "dodged_pct": round((lo / exit_px - 1) * 100, 2),
            "end_pct": round((last / exit_px - 1) * 100, 2),
            "hours_to_high": round((hi_at - t0).total_seconds() / 3600, 2),
            "watched_hours": round(min((now - t0).total_seconds(), WINDOW.total_seconds()) / 3600, 2),
            "done": done}


def key(row):
    return (str(row.get("strategy", "")), str(row["ts"]), row["symbol"])


def read(path):
    try:
        with path.open() as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def update(path, sells, data, now, timeframe="15Min"):
    """Re-judge every sale still inside its 24 hours (and any not seen yet); finished ones are kept as they are.
    Returns the number of sales checked. Uses one price request for all coins that need it."""
    rows = {key(r): r for r in read(path)}
    todo = [s for s in sells if s.get("side") == "sell" and (key(s) not in rows or str(rows[key(s)].get("done")) != "True")]
    todo = [s for s in todo if now - _t(s["ts"]) < WINDOW * 3]          # ignore ancient history
    if not todo:
        return 0
    start = min(_t(s["ts"]) for s in todo) - timedelta(minutes=15)
    bars = data.bars(sorted({s["symbol"] for s in todo}), timeframe, start, now)
    for s in todo:
        rows[key(s)] = judge(s, bars.get(s["symbol"]) or [], now)
    out = sorted(rows.values(), key=lambda r: str(r["ts"]))
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".csv.tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    tmp.replace(path)
    return len(todo)


def summarize(rows):
    """Counts and averages over finished sales: how often we sold too early, how much we missed."""
    done = [r for r in rows if str(r.get("done")) == "True" or r.get("done") is True]
    n = len(done)
    if not n:
        return {"judged": 0}
    count = lambda v: sum(1 for r in done if r["verdict"] == v)
    early = [float(r["missed_pct"]) for r in done if r["verdict"] == TOO_EARLY]
    return {"judged": n, "too_early_pct": round(count(TOO_EARLY) / n * 100, 1),
            "good_pct": round(count(GOOD) / n * 100, 1), "about_right_pct": round(count(ABOUT_RIGHT) / n * 100, 1),
            "avg_missed_when_early_pct": round(sum(early) / len(early), 2) if early else None}
