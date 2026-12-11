"""Bull, bear or sideways (2026-12-09, from Brandon's outside-AI checklist: "tag every period as bull/bear/sideways and
report per-regime performance; a strategy that only works in one regime is not a strategy"). The market's state each
day comes from Bitcoin, using only closes known before that day starts:

  bull      Bitcoin above its 200-day average and up over the last 30 days
  bear      Bitcoin below its 200-day average and down over the last 30 days
  sideways  everything else (the two disagree)
"""
from datetime import datetime, timedelta

NAMES = ("bull", "bear", "sideways")


def classify(past):
    """The state from the last 200+ daily closes before a day (oldest first)."""
    past = past[-200:]
    if len(past) < 200:
        return None
    last, month, ma = past[-1], past[-30], sum(past) / len(past)
    up = last / month - 1
    return "bull" if last > ma and up > 0 else "bear" if last < ma and up < 0 else "sideways"


def state_on(btc_rows, day):
    """The market's state on `day` (YYYY-MM-DD) from Bitcoin candles, using only days before it (the live lab)."""
    closes = {}
    for r in btc_rows:
        if r["t"][:10] < day:
            closes[r["t"][:10]] = r["c"]
    return classify([closes[d] for d in sorted(closes)])


def daily(btc_rows):
    """{date: "bull"|"bear"|"sideways"} from Bitcoin candles (any size); days without 200 days of history are left out."""
    closes = {}
    for r in btc_rows:
        closes[r["t"][:10]] = r["c"]                       # last close of each UTC day
    days = sorted(closes)
    out = {}
    for i in range(200, len(days)):
        out[days[i]] = classify([closes[d] for d in days[i - 200:i]])       # the 200 days before this one
    return out


def entry_day(t):
    """The UTC date a closed trade was opened."""
    ts = datetime.fromisoformat(t["ts"].replace("Z", "+00:00")) - timedelta(hours=t.get("held_hours") or 0)
    return ts.strftime("%Y-%m-%d")


def by_regime(trade_lists, reg):
    """{"bull": {"n", "avg"}, ...}: closed trades by the market's state on the day they were opened (avg % after costs)."""
    acc = {k: [] for k in NAMES}
    for trs in trade_lists:
        for t in trs:
            if t.get("side") in ("sell", "cover") and t.get("pnl_pct") is not None:
                r = reg.get(entry_day(t))
                if r:
                    acc[r].append(t["pnl_pct"])
    return {k: {"n": len(v), "avg": round(sum(v) / len(v) * 100, 2) if v else None} for k, v in acc.items()}


def summary(br, min_n=10):
    """One line: which states it makes money in (states with min_n+ trades)."""
    seen = [k for k in NAMES if br[k]["n"] >= min_n]
    good = [k for k in seen if (br[k]["avg"] or 0) > 0]
    if len(seen) < 2:
        return "too few trades per market state"
    if len(good) == len(seen):
        return "makes money in every market state"
    if not good:
        return "loses in every market state"
    return f"only makes money in {' and '.join(good)} markets"


def cell(br):
    f = lambda k: "—" if br[k]["avg"] is None else f"{br[k]['avg']:+.2f}% ({br[k]['n']})"
    return " / ".join(f(k) for k in NAMES)
