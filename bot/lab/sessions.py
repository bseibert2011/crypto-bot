"""Trading hours: which parts of the day each strategy makes or loses money in, and versions that only trade the
good ones.

Brandon liked the "best hours" idea from a TikTok trading bot (2026-12-08). Our own study had already found big crypto
moves are about 3x likelier in US daytime. The trap that bot fell into: pick the best hours of the last 30 days and
call it proven. Here, hours are learned on the first 60 of the 90 days and a version only goes forward if, on the last
30 days (which the choice never saw), it did better than the same strategy trading all day.

Sessions are in UTC (Eastern time is UTC-5 in winter):
"""
from datetime import timedelta

SESSIONS = [  # key, name, start hour UTC, end hour UTC (end not included)
    ("asia", "Asia (7 PM-2 AM ET)", 0, 7),
    ("london", "London (2-8 AM ET)", 7, 13),
    ("us_am", "US morning (8 AM-12 PM ET)", 13, 17),
    ("us_pm", "US afternoon (12-4 PM ET)", 17, 21),
    ("late", "US evening (4-7 PM ET)", 21, 24),
]
NAMES = {k: n for k, n, _, _ in SESSIONS}
MIN_TRADES = 40                     # a strategy needs this many trades before we try to pick its hours
MIN_SESSION_TRADES = 6


def session_of(dt):
    h = dt.hour
    return next(k for k, _, a, b in SESSIONS if a <= h < b)


def hours_ok(now, hours):
    """hours: list of session keys a strategy may buy in (None or empty: any time). Exits are never blocked."""
    return not hours or session_of(now) in hours


def _entry_time(sell):
    from datetime import datetime
    ts = datetime.fromisoformat(str(sell["ts"]).replace("Z", "+00:00"))
    return ts - timedelta(hours=float(sell.get("held_hours") or 0))


def report(trades, cut):
    """Per session: trades, win rate and money made, split into learn (before `cut`) and check (from `cut`) days.
    Trades are judged by when they were opened."""
    out = {k: {"learn": {"n": 0, "wins": 0, "pnl": 0.0}, "check": {"n": 0, "wins": 0, "pnl": 0.0}} for k, *_ in SESSIONS}
    for t in trades:
        if t.get("side") not in ("sell", "cover") or t.get("pnl") is None:
            continue
        t0 = _entry_time(t)
        part = "learn" if t0 < cut else "check"
        c = out[session_of(t0)][part]
        c["n"] += 1
        c["wins"] += t["pnl"] > 0
        c["pnl"] += t["pnl"]
    for k in out:
        for part in ("learn", "check"):
            c = out[k][part]
            c["pnl"] = round(c["pnl"], 2)
            c["win_pct"] = round(c["wins"] / c["n"] * 100, 1) if c["n"] else None
    return out


def pick_hours(rep):
    """Sessions that made money on the learn days with enough trades; None if dropping the rest wouldn't help."""
    good = [k for k, *_ in SESSIONS if rep[k]["learn"]["n"] >= MIN_SESSION_TRADES and rep[k]["learn"]["pnl"] > 0]
    bad = [k for k, *_ in SESSIONS if rep[k]["learn"]["pnl"] < 0]
    if not good or not bad:
        return None
    return good


def check_pnl(trades, cut, hours=None):
    """Money made by trades opened on the check days (optionally only those opened in `hours`)."""
    total = 0.0
    for t in trades:
        if t.get("side") in ("sell", "cover") and t.get("pnl") is not None:
            t0 = _entry_time(t)
            if t0 >= cut and (not hours or session_of(t0) in hours):
                total += t["pnl"]
    return round(total, 2)


def check_stats(trades, cut):
    """The unseen check days in one line: trades opened from `cut` on, the money they made and their profit factor
    (None if none lost)."""
    rows = [t["pnl"] for t in trades if t.get("side") in ("sell", "cover") and t.get("pnl") is not None
            and _entry_time(t) >= cut]
    won, lost = sum(x for x in rows if x > 0), -sum(x for x in rows if x < 0)
    return {"n": len(rows), "pnl": round(sum(rows), 2), "pf": round(won / lost, 2) if lost else None}


def describe(hours):
    return ", ".join(NAMES[h] for h in hours)


# ---------- market mood (Bitcoin up / down / choppy), the same honest way as trading hours
MOODS = ["up", "down", "chop"]
MOOD_NAMES = {"up": "up market", "down": "down market", "chop": "choppy market"}


def _with_entry_mood(trades):
    """Each closed trade with the market mood when it was opened (taken from its buy or short)."""
    last, out = {}, []
    for t in sorted(trades, key=lambda t: str(t["ts"])):
        if t.get("side") in ("buy", "short"):
            last[t["symbol"]] = t.get("regime")
        elif t.get("side") in ("sell", "cover") and t.get("pnl") is not None:
            out.append((t, last.get(t["symbol"])))
    return out


def mood_report(trades, cut):
    out = {k: {"learn": {"n": 0, "pnl": 0.0}, "check": {"n": 0, "pnl": 0.0}} for k in MOODS}
    for t, mood in _with_entry_mood(trades):
        if mood not in out:
            continue
        c = out[mood]["learn" if _entry_time(t) < cut else "check"]
        c["n"] += 1
        c["pnl"] = round(c["pnl"] + t["pnl"], 2)
    return out


def pick_moods(rep):
    good = [k for k in MOODS if rep[k]["learn"]["n"] >= MIN_SESSION_TRADES and rep[k]["learn"]["pnl"] > 0]
    bad = [k for k in MOODS if rep[k]["learn"]["pnl"] < 0]
    return good if good and bad else None


def mood_check_pnl(trades, cut, moods=None):
    return round(sum(t["pnl"] for t, m in _with_entry_mood(trades)
                     if _entry_time(t) >= cut and (not moods or m in moods)), 2)
