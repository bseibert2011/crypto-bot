import math
from datetime import datetime, timedelta, timezone

from bot.lab import sr

T0 = datetime(2026, 1, 1, tzinfo=timezone.utc)


def _b(rows):
    return [{"t": (T0 + timedelta(days=i)).strftime("%Y-%m-%dT00:00:00Z"), "o": o, "h": h, "l": l, "c": c, "v": v}
            for i, (o, h, l, c, v) in enumerate(rows)]


def _range(n=80, lo=100.0, hi=110.0, period=16):
    """Price swinging between support ~lo and resistance ~hi."""
    out = []
    for i in range(n):
        ph = (i % period) / period
        mid = lo + (hi - lo) * (1 - abs(2 * ph - 1))
        out.append((mid, mid + 0.6, mid - 0.6, mid + 0.1, 10.0 + (5 if ph < 0.1 or abs(ph - 0.5) < 0.07 else 0)))
    return out


def test_pivots_are_strict_and_need_n_candles_after():
    b = _b(_range())
    piv = sr.pivots(b, 5)
    lows = [p for p in piv if p[1] == "low"]
    highs = [p for p in piv if p[1] == "high"]
    assert lows and highs and all(len(b) - 1 - i >= 5 for i, _, _ in piv)
    assert all(abs(p[2] - 99.4) < 0.5 for p in lows) and all(abs(p[2] - 110.6) < 0.5 for p in highs)


def test_zones_touches_strength_and_report():
    b = _b(_range())
    a = sr.analyze(b, 5)
    sup = [z for z in a["zones"] if z["kind"] == "support"][0]
    res = [z for z in a["zones"] if z["kind"] == "resistance"][0]
    assert sup["touches"] >= 3 and sup["strength"] == "strong" and res["touches"] >= 3
    assert sup["high"] - sup["low"] >= a["tol"] / 2 - 1e-9                        # a zone, not a line
    rep = "\n".join(sr.report(b, 5, "TEST", "daily"))
    assert "support zone" in rep and "2026-01-" in rep and "Nearest support below" in rep


def test_role_reversal_after_two_closes_beyond():
    rows = _range(64) + [(111, 113.5, 110.8, 113.2, 30), (113, 114.5, 112.9, 114.2, 20), (114, 115, 113.5, 114.5, 10)]
    a = sr.analyze(_b(rows), 5)
    res = [z for z in a["zones"] if z["from"] == "high"][0]
    assert res["flipped_at"] is not None and res["role"] == "support"


def test_uptrend_line_on_log_scale_rejects_closes_through_and_steep_lines():
    rows, px = [], 100.0
    for i in range(90):                       # rising zig-zag: higher lows every 10 candles
        ph = i % 10
        px *= 1.006 if ph < 6 else 0.994
        rows.append((px, px * 1.004, px * 0.996, px, 10.0))
    a = sr.analyze(_b(rows), 3)
    up = [t for t in a["trendlines"] if t["kind"] == "uptrend"]
    assert up and up[0]["touches"] >= 3 and up[0]["strength"] == "confirmed" and up[0]["broken_at"] is None
    assert a["trend"] in ("up", "sideways")



def test_lines_steeper_than_60_degrees_on_screen_are_rejected():
    flat = _range(70, 100, 104, 10)                       # a long flat stretch frames the window
    jump, px = [], 104.0
    for i in range(12):                                   # then a quick thrust with two higher lows 3 candles apart
        px *= 1.05 if i % 4 != 3 else 0.97
        jump.append((px, px * 1.002, px * 0.995, px, 10.0))
    b = _b(flat + jump + [(px, px * 1.002, px * 0.995, px, 10.0)] * 4)
    a = sr.analyze(b, 2)
    span = math.log(max(x["h"] for x in b) / min(x["l"] for x in b))
    lim = sr.MAX_ANGLE * sr.ASPECT * span / len(b)
    assert all(abs(t["slope"]) <= lim + 1e-12 for t in a["trendlines"])


def test_zone_bounce_and_zone_break_signals():
    hist = _b(_range(80))
    sup = [z for z in sr.analyze(hist, 5)["zones"] if z["kind"] == "support"][0]
    dip = [{"t": "x", "o": sup["high"] + 0.2, "h": sup["high"] + 1.0, "l": sup["high"] - 0.1, "c": sup["high"] + 0.6, "v": 1.0}]
    flat = [{"t": "x", "o": 105, "h": 105.5, "l": 104.5, "c": 105, "v": 1.0}] * 3
    p = {"sr_mode": "zone_bounce", "sr_touches": 2, "lvl_chart": 1440}
    assert sr.signal({"b15": flat + dip}, p, hist) is not None
    a = sr.analyze(hist, 5)
    res = [z for z in a["zones"] if z["from"] == "high"][0]
    up = lambda c: {"t": "x", "o": c - 0.3, "h": c + 0.3, "l": c - 0.5, "c": c, "v": 1.0}
    brk = [up(105), up(res["high"] - 0.1), up(res["high"] + a["tol"] + 0.2), up(res["high"] + a["tol"] + 0.5)]
    q = {"sr_mode": "zone_break", "sr_touches": 2, "lvl_chart": 1440}
    assert sr.signal({"b15": brk}, q, hist) is not None
    assert sr.signal({"b15": brk[:-1]}, q, hist) is None                          # only one close beyond: not yet


def test_not_enough_data():
    assert sr.analyze(_b(_range(10)), 5) is None
    assert sr.analyze(_b(_range(40)), 5)["enough"] is False


def test_flip_retest_only_after_a_real_flip():
    hist = _b(_range(80))
    p = {"sr_mode": "flip_retest", "sr_touches": 2, "lvl_chart": 1440}
    bar = {"t": "x", "o": 99.0, "h": 112.0, "l": 98.0, "c": 111.5, "v": 1.0}
    assert sr.signal({"b15": [bar] * 4}, p, hist) is None             # resistance below price but never flipped


def test_a_flipped_zone_flips_back_when_the_price_falls_through_again():
    up = [(111, 113.5, 110.8, 113.2, 30), (113, 114.5, 112.9, 114.2, 20), (114, 115, 113.5, 114.5, 10)]
    down = [(108, 108.5, 104, 104.5, 10), (104, 104.5, 101, 101.5, 10), (101, 102, 100.5, 101.0, 10)]
    a = sr.analyze(_b(_range(64) + up + down), 5)
    res = [z for z in a["zones"] if z["from"] == "high"][0]
    assert res["role"] == "resistance" and res["flipped_at"] is None              # back to resistance, price below it
