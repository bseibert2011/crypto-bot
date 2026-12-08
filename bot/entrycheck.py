"""Judge the timing of every buy, the way bot/afterexit.py judges every sale.

R = the trade's risk (how far its stop was under the buy price, kept between 3% and 15%). Half of that is the bar.
  - "good timing": in the 4 hours after the buy, the price rose half an R before it fell half an R.
  - "bought late": it fell half an R first, and the coin had already run up a full R or more in the hour before
    the buy (we chased a move that was ending).
  - "could have waited": it fell half an R first, without that run-up (a cheaper price came soon after).
  - "flat": neither within 4 hours.
If both happen inside the same candle, it counts as falling first (the cautious read).

Also records run_up_pct (how far the price had climbed from the hour's low to our buy: how late we were),
cheaper_pct (the lowest price in the 4 hours after, against our buy) and minutes_to_low.
Used by the contest bot (data/entry_check.csv), the live lab (lab/live/entry_check.csv) and the past-price test.
"""
import csv
from datetime import datetime, timedelta

BEFORE, AFTER = timedelta(hours=1), timedelta(hours=4)
R_MIN, R_MAX, R_DEFAULT = 0.03, 0.15, 0.05
GOOD, LATE, WAIT, FLAT, WATCHING = "good timing", "bought late", "could have waited", "flat", "watching"
FIELDS = ["strategy", "ts", "symbol", "entry", "r_pct", "verdict", "run_up_pct", "cheaper_pct", "minutes_to_low",
          "rose_pct", "done"]


def _t(ts):
    return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))


def risk_pct(buy):
    try:
        r = (float(buy["price"]) - float(buy["stop"])) / float(buy["price"])
    except (KeyError, TypeError, ValueError, ZeroDivisionError):
        r = R_DEFAULT
    return min(max(r, R_MIN), R_MAX)


def judge(buy, bars, now):
    t0, px = _t(buy["ts"]), float(buy["price"])
    r = risk_pct(buy)
    up, down = px * (1 + r / 2), px * (1 - r / 2)
    before = [b for b in bars if t0 - BEFORE <= _t(b["t"]) < t0]
    low_before = min([float(b["l"]) for b in before] or [px])
    run_up = px / low_before - 1 if low_before else 0.0
    first, lo, lo_at, hi = None, px, t0, px
    for b in bars:
        bt = _t(b["t"])
        if bt < t0 or bt >= t0 + AFTER:
            continue
        h, l = float(b["h"]), float(b["l"])
        if first is None:
            if l <= down:
                first = "down"
            elif h >= up:
                first = "up"
        if l < lo:
            lo, lo_at = l, bt
        hi = max(hi, h)
    done = now >= t0 + AFTER
    if first == "up":
        verdict = GOOD
    elif first == "down":
        verdict = LATE if run_up >= r else WAIT
    else:
        verdict = FLAT if done else WATCHING
    return {"strategy": buy.get("strategy", ""), "ts": buy["ts"], "symbol": buy["symbol"], "entry": px,
            "r_pct": round(r * 100, 2), "verdict": verdict, "run_up_pct": round(run_up * 100, 2),
            "cheaper_pct": round((lo / px - 1) * 100, 2), "minutes_to_low": round((lo_at - t0).total_seconds() / 60),
            "rose_pct": round((hi / px - 1) * 100, 2), "done": done}


def key(row):
    return (str(row.get("strategy", "")), str(row["ts"]), row["symbol"])


def read(path):
    try:
        with path.open() as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def update(path, trades, data, now, timeframe="15Min"):
    """Re-judge buys still inside their 4 hours (and new ones); finished ones are kept. One price request per call."""
    rows = {key(r): r for r in read(path)}
    todo = [t for t in trades if t.get("side") == "buy" and (key(t) not in rows or str(rows[key(t)].get("done")) != "True")]
    todo = [t for t in todo if now - _t(t["ts"]) < AFTER * 6]
    if not todo:
        return 0
    start = min(_t(t["ts"]) for t in todo) - BEFORE - timedelta(minutes=15)
    bars = data.bars(sorted({t["symbol"] for t in todo}), timeframe, start, now)
    for t in todo:
        rows[key(t)] = judge(t, bars.get(t["symbol"]) or [], now)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".csv.tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(rows.values(), key=lambda r: str(r["ts"])))
    tmp.replace(path)
    return len(todo)


def summarize(rows):
    done = [r for r in rows if str(r.get("done")) == "True" or r.get("done") is True]
    n = len(done)
    if not n:
        return {"judged": 0}
    pct = lambda v: round(sum(1 for r in done if r["verdict"] == v) / n * 100, 1)
    runs = sorted(float(r["run_up_pct"]) for r in done)
    return {"judged": n, "good_pct": pct(GOOD), "late_pct": pct(LATE), "wait_pct": pct(WAIT), "flat_pct": pct(FLAT),
            "median_run_up_pct": runs[n // 2]}
