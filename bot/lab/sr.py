"""Support, resistance and trend lines by Brandon's rules (2026-12-11, docs/sr-rules.md).

  pivots       a swing high's high is higher than the highs of the N candles before AND after it (a swing low the
               same with lows); N = 5 on daily candles, 3 intraday, 2 weekly. Only candles with N finished candles
               after them count, so nothing peeks ahead.
  zones        swing lows (support) or highs (resistance) within the tolerance of each other, grouped into a price
               ZONE; tolerance = 0.5 x ATR(14), or 1% of price without an ATR. Valid with 2+ touches, strong with 3+.
               Ranked by touches, volume at the touches, how recent, and whether it held on a closing basis.
  role reversal  a level the price closed beyond by more than the tolerance for 2+ candles in a row flips: broken
               resistance becomes support, broken support becomes resistance.
  round numbers  the nearest round prices above and below (e.g. $100,000 BTC), and the highest high / lowest low of
               the history given (the 52-week ones when a year of daily candles is given).
  trend lines  uptrend: 2+ rising swing lows joined under the candles; downtrend: 2+ falling swing highs over them. On
               a log scale (crypto). Valid only if no candle CLOSES through it between the anchors (wicks allowed);
               2 touches tentative, 3+ confirmed; lines steeper than 60 degrees rejected; broken when a close goes
               beyond it by more than the tolerance.

The "60 degrees on a normal chart scale" needs a scale: we read it the way a chart program frames it, the candles given
filling a window twice as wide as it is tall, top to bottom = their highest high to lowest low (log scale). A line is
rejected when it looks steeper than 60 degrees in that window.

analyze() gives the full report (with every pivot used, date and price); signal() turns it into the lab's entries.
"""
import math

from bot.indicators import atr as _atr

N_BY_CHART = {15: 3, 60: 3, 240: 3, 1440: 5, 10080: 2}
MAX_ANGLE = math.tan(math.radians(60))
ASPECT = 2.0                  # chart window width / height
_MEMO = {}


def pivots(b, n):
    """[(index, "high"|"low", price)] of strict swing points with n finished candles on each side."""
    out = []
    for i in range(n, len(b) - n):
        hi, lo = b[i]["h"], b[i]["l"]
        if all(hi > b[j]["h"] for j in range(i - n, i + n + 1) if j != i):
            out.append((i, "high", hi))
        if all(lo < b[j]["l"] for j in range(i - n, i + n + 1) if j != i):
            out.append((i, "low", lo))
    return out


def tolerance(b):
    a = _atr(b[-15:], 14) if len(b) >= 15 else None
    return 0.5 * a if a else 0.01 * b[-1]["c"]


def zones(b, piv, tol):
    """Price zones from pivots of one kind each ("support" from lows, "resistance" from highs), strongest first."""
    out = []
    for kind, which in (("support", "low"), ("resistance", "high")):
        pts = sorted((p for p in piv if p[1] == which), key=lambda p: p[2])
        groups, cur = [], []
        for p in pts:
            if cur and p[2] - cur[0][2] > tol:
                groups.append(cur)
                cur = []
            cur.append(p)
        if cur:
            groups.append(cur)
        for g in groups:
            if len(g) < 2:
                continue
            lo, hi = min(p[2] for p in g), max(p[2] for p in g)
            if hi - lo < tol / 2:                              # a zone, not a line: at least half a tolerance wide
                mid = (lo + hi) / 2
                lo, hi = mid - tol / 4, mid + tol / 4
            idx = sorted(p[0] for p in g)
            first, last = idx[0], idx[-1]
            if which == "low":
                held = all(b[k]["c"] >= lo - tol for k in range(first, last + 1))
            else:
                held = all(b[k]["c"] <= hi + tol for k in range(first, last + 1))
            vol = sum(b[k]["v"] for k in idx) / len(idx)
            out.append({"kind": kind, "low": lo, "high": hi, "touches": len(g), "pivots": idx, "last": last,
                        "held": held, "vol": vol, "from": which})
    if not out:
        return out
    avg_v = sum(x["v"] for x in b) / len(b) or 1.0
    n = len(b)
    for z in out:
        z["score"] = z["touches"] * 2 + min(2.0, z["vol"] / avg_v) + (1 - (n - 1 - z["last"]) / n) + (1 if z["held"] else 0)
        z["strength"] = "strong" if z["touches"] >= 3 and z["held"] else "moderate" if z["held"] else "weak"
    return sorted(out, key=lambda z: -z["score"])


def roles(b, zs, tol):
    """Current role of each zone. Starting from what it was made of (lows: support, highs: resistance), every time the
    price closes beyond it by more than tol for 2+ candles in a row the role flips (role reversal); it can flip back
    and forth. flipped_at = the candle of the latest flip, None when the zone is back in (or never left) its first role."""
    for z in zs:
        role = start = "support" if z["from"] == "low" else "resistance"
        up = down = 0
        flip_at = None
        for k in range(z["last"] + 1, len(b)):
            c = b[k]["c"]
            up = up + 1 if c > z["high"] + tol else 0
            down = down + 1 if c < z["low"] - tol else 0
            if role == "resistance" and up >= 2:
                role, flip_at, up = "support", k, 0
            elif role == "support" and down >= 2:
                role, flip_at, down = "resistance", k, 0
        z["role"] = role
        z["flipped_at"] = flip_at if role != start else None
    return zs


def _line(b, i, j, which):
    k = "l" if which == "low" else "h"
    yi, yj = math.log(b[i][k]), math.log(b[j][k])
    return yi, (yj - yi) / (j - i)


def trendlines(b, piv, tol):
    """Valid uptrend lines (rising swing lows) and downtrend lines (falling swing highs) on a log scale."""
    out = []
    n = len(b)
    span = math.log(max(x["h"] for x in b) / min(x["l"] for x in b)) or 1e-9
    max_slope = MAX_ANGLE * ASPECT * span / n                  # 60 degrees on screen, in log price per candle
    for which, kind in (("low", "uptrend"), ("high", "downtrend")):
        pts = [p for p in piv if p[1] == which][-12:]
        best = None
        for x in range(len(pts)):
            for y in range(x + 1, len(pts)):
                i, j = pts[x][0], pts[y][0]
                if (which == "low" and not pts[y][2] > pts[x][2]) or (which == "high" and not pts[y][2] < pts[x][2]):
                    continue                                   # rising lows / falling highs only
                y0, s = _line(b, i, j, which)
                if abs(s) > max_slope:
                    continue                                   # steeper than 60 degrees
                at = lambda k: math.exp(y0 + s * (k - i))
                if which == "low" and any(b[k]["c"] < at(k) for k in range(i + 1, j)):
                    continue                                   # a close went through it between the anchors
                if which == "high" and any(b[k]["c"] > at(k) for k in range(i + 1, j)):
                    continue
                touches, lastk = [i, j], j
                for k in range(j + 1, n):
                    line = at(k)
                    near = (abs(b[k]["l"] - line) <= tol and b[k]["c"] >= line) if which == "low" else \
                        (abs(b[k]["h"] - line) <= tol and b[k]["c"] <= line)
                    if near and k - lastk >= 3:
                        touches.append(k)
                        lastk = k
                broken_at = None
                for k in range(j + 1, n):
                    if (which == "low" and b[k]["c"] < at(k) - tol) or (which == "high" and b[k]["c"] > at(k) + tol):
                        broken_at = k
                        break
                cand = {"kind": kind, "anchors": [i, j], "touches": len(touches), "touch_idx": touches,
                        "slope": s, "now": at(n - 1), "next": at(n), "broken_at": broken_at,
                        "strength": "confirmed" if len(touches) >= 3 else "tentative"}
                key = (broken_at is None, len(touches), j)
                if best is None or key > best[0]:
                    best = (key, cand)
        if best:
            out.append(best[1])
    return out


def round_levels(px):
    step = 10 ** math.floor(math.log10(px))
    half = step / 2
    below = math.floor(px / half) * half
    return {"below": below if below < px else below - half, "above": below + half}


def analyze(b, n):
    """The full picture for finished candles b (oldest first)."""
    if len(b) < 2 * n + 3:
        return None
    tol = tolerance(b)
    piv = pivots(b, n)
    zs = roles(b, zones(b, piv, tol), tol)
    tl = trendlines(b, piv, tol)
    px = b[-1]["c"]
    sup = [z for z in zs if z["role"] == "support" and z["low"] <= px]
    res = [z for z in zs if z["role"] == "resistance" and z["high"] >= px]
    up = next((t for t in tl if t["kind"] == "uptrend" and t["broken_at"] is None), None)
    dn = next((t for t in tl if t["kind"] == "downtrend" and t["broken_at"] is None), None)
    trend = "up" if up and not dn else "down" if dn and not up else "sideways"
    return {"tol": tol, "pivots": piv, "zones": zs, "trendlines": tl, "round": round_levels(px),
            "high": max(x["h"] for x in b), "low": min(x["l"] for x in b),
            "support": max(sup, key=lambda z: z["high"]) if sup else None,
            "resistance": min(res, key=lambda z: z["low"]) if res else None, "trend": trend, "enough": len(b) >= 50}


def _cached(m, hist, n):
    key = (hist[-1]["t"], hist[-1]["c"], hist[-1]["h"], hist[-1]["l"], hist[0]["c"], len(hist), n)   # same candles, same answer
    a = _MEMO.get(key)
    if a is None:
        if len(_MEMO) > 20000:
            _MEMO.clear()
        a = _MEMO[key] = analyze(hist, n)
    return a


def signal(m, p, hist):
    """Entries by Brandon's rules. hist: the finished candles the lines are drawn on; m["b15"]: the strategy's own
    chart, whose last candle is the one acting. Modes (sr_mode):
      zone_bounce   the price dips into a support zone (sr_touches+ touches, held on closing basis) and closes back
                    above it on a rising candle
      zone_break    two closes in a row above a resistance zone by more than the tolerance (the rule's 2-candle
                    confirmation), the candle before still under it
      flip_retest   a broken resistance zone (now support, role reversal) is tested from above and holds
      trend_bounce  the price touches a confirmed (sr_touches+) uptrend line and closes above it
      trend_break   the close breaks above a downtrend line (sr_touches+ touches) by more than the tolerance
    Score: the zone's or line's touches."""
    b = m["b15"]
    if len(b) < 4 or not hist:
        return None
    n = p.get("sr_n") or N_BY_CHART.get(p.get("lvl_chart") or p.get("chart", 15), 3)
    a = _cached(m, hist, n)
    if not a or not a["enough"]:
        return None
    last, prev, prev2 = b[-1], b[-2], b[-3]
    tol, need, mode = a["tol"], p.get("sr_touches", 2), p.get("sr_mode", "zone_bounce")
    if mode == "zone_bounce":
        for z in a["zones"]:
            if z["role"] == "support" and z["touches"] >= need and z["held"] and z["flipped_at"] is None and \
                    last["l"] <= z["high"] and last["c"] > z["high"] and last["c"] > last["o"] and last["l"] >= z["low"] - tol:
                return float(z["touches"])
        return None
    if mode == "zone_break":
        for z in a["zones"]:
            if z["from"] == "high" and z["touches"] >= need and z["flipped_at"] is None and \
                    last["c"] > z["high"] + tol and prev["c"] > z["high"] + tol and prev2["c"] <= z["high"] + tol:
                return float(z["touches"])
        return None
    if mode == "flip_retest":
        for z in a["zones"]:
            if z["from"] == "high" and z["flipped_at"] is not None and z["role"] == "support" and z["touches"] >= need and \
                    len(hist) - z["flipped_at"] <= p.get("lvl_recent", 24) and \
                    last["l"] <= z["high"] + tol and last["c"] > z["high"] and last["c"] > last["o"]:
                return float(z["touches"])
        return None
    t_up = next((t for t in a["trendlines"] if t["kind"] == "uptrend"), None)
    t_dn = next((t for t in a["trendlines"] if t["kind"] == "downtrend"), None)
    if mode == "trend_bounce":
        t = t_up
        if t and t["broken_at"] is None and t["touches"] >= max(need, 3) and \
                abs(last["l"] - t["next"]) <= tol and last["c"] > t["next"] and last["c"] > last["o"]:
            return float(t["touches"])
        return None
    if mode == "trend_break":
        t = t_dn
        if t and t["broken_at"] is None and t["touches"] >= need and last["c"] > t["next"] + tol and prev["c"] <= t["now"] + tol:
            return float(t["touches"])
        return None
    return None


def report(b, n, symbol, chart_name):
    """The rules' output format, with every pivot used (date + price), as Markdown lines."""
    a = analyze(b, n)
    if not a:
        return [f"### {symbol} ({chart_name})", "", f"Not enough data: {len(b)} candles.", ""]
    d = lambda i: b[i]["t"][:16].replace("T", " ")
    f = lambda x: f"${x:,.2f}" if x < 1000 else f"${x:,.0f}"
    px = b[-1]["c"]
    out = [f"### {symbol} ({chart_name}, {len(b)} candles to {d(len(b) - 1)} UTC, last close {f(px)})", "",
           ("" if a["enough"] else "Fewer than 50 candles: not enough data to trust these lines. ") +
           f"Tolerance (0.5 x ATR 14): {f(a['tol'])}. Pivots: N = {n} candles each side.", "",
           "| Type | Zone / line | Anchor pivots (date, price) | Now | Touches | Strength | Status |", "|---|---|---|---|---|---|---|"]
    for z in a["zones"][:8]:
        piv = "; ".join(f"{d(i)} {f(b[i]['l' if z['from'] == 'low' else 'h'])}" for i in z["pivots"])
        status = ("broken, flipped to " + z["role"]) if z["flipped_at"] is not None else "holding" if z["held"] else "closed through once"
        out.append(f"| {z['kind']} zone (now {z['role']}) | {f(z['low'])}-{f(z['high'])} | {piv} | — | {z['touches']} | "
                   f"{z['strength']} | {status} |")
    for t in a["trendlines"]:
        k = "l" if t["kind"] == "uptrend" else "h"
        anc = "; ".join(f"{d(i)} {f(b[i][k])}" for i in t["anchors"])
        out.append(f"| {t['kind']} line (log scale) | — | {anc} | {f(t['now'])} | {t['touches']} | {t['strength']} | "
                   f"{'broken ' + d(t['broken_at']) if t['broken_at'] is not None else 'holding'} |")
    s, r = a["support"], a["resistance"]
    out += ["", f"Nearest support below: {f(s['low']) + '-' + f(s['high']) if s else 'none found'}. "
            f"Nearest resistance above: {f(r['low']) + '-' + f(r['high']) if r else 'none found'}. "
            f"Trend: {a['trend']}. Round numbers: {f(a['round']['below'])} below, {f(a['round']['above'])} above. "
            f"Highest high / lowest low of these candles: {f(a['high'])} / {f(a['low'])}.", ""]
    return out
