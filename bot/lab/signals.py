"""Entry ideas the lab can test. Each takes a market snapshot for one coin and returns a score (bigger = better)
or None.

snapshot keys: b15 (recent 15-min candles, oldest first; the last one may still be forming),
frac (how much of that last candle has happened, 1.0 = finished), trend (hourly close above its 50-hour
average; None = not enough history), btc_4h (Bitcoin's change over 4 hours, or None), btc_trend (Bitcoin's
hourly close above its 200-hour average; None = not enough history), symbol, now (the moment, UTC),
btc_b15 (Bitcoin's recent 15-min candles, only for families in NEEDS_BTC; upside down for shorts).
"""
import hashlib

from bot.indicators import ema


def _btc_ok(m, p):
    if p.get("btc_daily") and m.get("btc_trend") is not True:      # Bitcoin above its 200-hour average
        return False
    if not p.get("use_btc_filter", True):
        return True
    return m["btc_4h"] is None or m["btc_4h"] >= p["btc_4h_min_change"]


def _trend_ok(m, p):
    return not p.get("use_trend", True) or m["trend"] is True


def breakout(m, p):
    """The contest bot's rule (bot/strategy.entry_signal), able to judge a candle that is still forming."""
    b, n = m["b15"], p["breakout_lookback"]
    if len(b) < n + 2 or not _btc_ok(m, p):
        return None
    last, prior = b[-1], b[-n - 1:-1]
    if last["c"] <= max(x["h"] for x in prior):
        return None
    avg = sum(x["v"] for x in prior) / n
    need = p["vol_mult"] * avg * m["frac"]          # volume so far, pro-rated for a forming candle
    if avg <= 0 or last["v"] < need:
        return None
    if not _trend_ok(m, p):
        return None
    return last["v"] / (avg * m["frac"])


def rsi(closes, period=14):
    if len(closes) < period + 1:
        return None
    gains = losses = 0.0
    for a, b in zip(closes[-period - 1:-1], closes[-period:]):
        d = b - a
        gains += max(d, 0)
        losses += max(-d, 0)
    if losses == 0:
        return 100.0
    rs = gains / losses
    return 100 - 100 / (1 + rs)


def rsi_dip(m, p):
    b = m["b15"]
    if len(b) < 20 or not _trend_ok(m, p) or not _btc_ok(m, p):
        return None
    closes = [x["c"] for x in b]
    r = rsi(closes[:-1])
    if r is None or r >= p.get("rsi_max", 30):
        return None
    if closes[-1] <= closes[-2]:                    # wait for the bounce to start
        return None
    return p.get("rsi_max", 30) - r + 1


def ema_cross(m, p):
    b = m["b15"]
    if len(b) < 40 or not _trend_ok(m, p) or not _btc_ok(m, p):
        return None
    closes = [x["c"] for x in b]
    before = ema(closes[:-1], 9) - ema(closes[:-1], 21)
    now = ema(closes, 9) - ema(closes, 21)
    if before <= 0 < now:
        return 1 + now / closes[-1] * 100
    return None


def vol_spike(m, p):
    b = m["b15"]
    if len(b) < 22 or not _btc_ok(m, p):
        return None
    last, prior = b[-1], b[-21:-1]
    if last["o"] <= 0 or last["c"] / last["o"] - 1 < p.get("spike_pct", 0.03):
        return None
    avg = sum(x["v"] for x in prior) / 20
    if avg <= 0 or last["v"] < p.get("spike_vol", 3.0) * avg * m["frac"]:
        return None
    return last["v"] / (avg * m["frac"])


def momentum(m, p):
    """Price up mom_pct or more over the last mom_bars candles, still rising, on above-normal volume."""
    b, k = m["b15"], int(p.get("mom_bars", 3))
    if len(b) < max(k, 20) + 2 or not _btc_ok(m, p) or not _trend_ok(m, {**p, "use_trend": p.get("use_trend", False)}):
        return None
    last, base = b[-1], b[-k - 1]
    gain = last["c"] / base["c"] - 1 if base["c"] else 0
    if gain < p.get("mom_pct", 0.02) or last["c"] <= last["o"]:
        return None
    avg = sum(x["v"] for x in b[-21:-1]) / 20
    if avg <= 0 or last["v"] < p.get("mom_vol", 1.5) * avg * m["frac"]:
        return None
    return gain * 100


def drop_bounce(m, p):
    """After a sharp drop (drop_pct over drop_bars candles), buy the first up candle on heavy volume."""
    b, k = m["b15"], int(p.get("drop_bars", 4))
    if len(b) < max(k, 20) + 2 or not _btc_ok(m, {**p, "use_btc_filter": p.get("use_btc_filter", False)}):
        return None
    last, prev = b[-1], b[-k - 1:-1]
    top = max(x["h"] for x in prev)
    low = min(x["l"] for x in prev + [last])
    if not top or low / top - 1 > -p.get("drop_pct", 0.05):
        return None
    if last["c"] <= last["o"] or last["c"] <= b[-2]["c"]:
        return None
    avg = sum(x["v"] for x in b[-21:-1]) / 20
    if avg <= 0 or last["v"] < p.get("bounce_vol", 1.5) * avg * m["frac"]:
        return None
    return (1 - low / top) * 100


def random_entry(m, p):
    """The control group: buys at random (about rand_pct of the time per coin per look). Any strategy worth keeping
    must beat this. Repeatable: the same coin and candle always give the same answer."""
    b = m["b15"]
    if not b or (p.get("coins") and m.get("symbol") not in p["coins"]):
        return None
    h = hashlib.sha256(f"{m.get('symbol')}|{b[-1]['t']}|{round(m['frac'], 3)}|{p.get('rand_seed', 1)}".encode()).digest()
    u = int.from_bytes(h[:8], "big") / 2 ** 64
    return 1 - u if u < p.get("rand_pct", 0.02) else None


def early_signs(m, p):
    """Buys when every early sign in p["conds"] ([[sign, low, high], ...]) is present. The signs come from the
    lab's big-move study (bot/lab/moves.py), measured by the same code."""
    from bot.lab.moves import features
    f = features(m["b15"], m["frac"], m.get("btc_4h"), m.get("ctx"))
    if f is None or not p.get("conds"):
        return None
    if all(f.get(k) is not None and lo <= f[k] < hi for k, lo, hi in p["conds"]):   # unknown number = no signal
        return 1 + f["vol_ratio"]
    return None


def smart_money(m, p):
    """Follow Hyperliquid's top traders (bot/smartmoney.py): buy when at least sm_traders of them opened longs on this
    coin within the last sm_window minutes, for sm_usd or more in total, and more was bought than sold.
    Live only: the past-price test has no trader data (and would flatter them, since they're picked on recent wins)."""
    from datetime import datetime, timedelta
    ev, now = m.get("smart") or [], m.get("now")
    if not ev or now is None:
        return None
    cut = now - timedelta(minutes=p.get("sm_window", 60))
    recent = [e for e in ev if cut <= datetime.fromisoformat(e["ts"]) <= now]
    bulls = [e for e in recent if e["action"] == "buy"]
    bears = [e for e in recent if e["action"] in ("sell", "close long")]
    traders = {e["trader"] for e in bulls}
    bought, sold = sum(e["usd"] for e in bulls), sum(e["usd"] for e in bears)
    if len(traders) >= p.get("sm_traders", 1) and bought >= p.get("sm_usd", 25000) and bought > sold:
        return len(traders) + bought / 1e6
    return None


def _ctx(m):
    return m.get("ctx") or {}


def _turning_up(m):
    b = m["b15"]
    return len(b) >= 2 and b[-1]["c"] > b[-1]["o"] and b[-1]["c"] > b[-2]["c"]


def trend_daily(m, p):
    """Daily trend-following: the coin closed yesterday at a new 20-day high and sits above its 50-day average
    (and, by default, Bitcoin isn't in a downtrend). Meant for long holds: give it wide exits."""
    c = _ctx(m)
    if c.get("dhigh20") is None or c.get("ma50") is None or c["dhigh20"] < 0 or c["ma50"] <= 0:
        return None
    if p.get("need_btc_up", True) and (c.get("btc_regime") is None or c["btc_regime"] < -0.03):
        return None
    return 1 + (c.get("ret30") or 0)


def strength(m, p):
    """Buy the strongest coins: top of our coins by 7-day change (rank7 >= rank_min), still up on the week."""
    c = _ctx(m)
    if c.get("rank7") is None or c["rank7"] < p.get("rank_min", 0.85) or (c.get("ret7") or 0) <= 0:
        return None
    if p.get("need_turn", False) and not _turning_up(m):
        return None
    return c["rank7"] + (c.get("ret7") or 0)


def crowded_fade(m, p):
    """Bet against a crowded trade: shorts are paying longs heavily (funding at or below fund_max, negative) and the
    price is turning up: a short squeeze setup. (As a short: longs crowded and the price turning down.)"""
    c = _ctx(m)
    f = c.get("funding")
    if f is None or f > p.get("fund_max", -0.00002) or not _turning_up(m):
        return None
    return -f * 1e4


def fear_buy(m, p):
    """Buy extreme fear: Fear & Greed at or below fng_max and the price turning up. (As a short: extreme greed.)"""
    c = _ctx(m)
    if c.get("fng") is None or c["fng"] > p.get("fng_max", 20) or not _turning_up(m):
        return None
    return 100 - c["fng"]


def stocks_follow(m, p):
    """Follow the stock market: the Nasdaq is up at least ndx_min today, the S&P 500 rose at least spx_min in the last
    hour (so the stock market is open), and the coin is turning up but has moved less than the stocks (catch-up).
    As a short: stocks falling and the coin turning down."""
    c = _ctx(m)
    nd, s1 = c.get("ndx_day"), c.get("spx_1h")
    if nd is None or s1 is None or nd < p.get("ndx_min", 0.008) or s1 < p.get("spx_min", 0.002):
        return None
    b = m["b15"]
    if not _turning_up(m) or len(b) < 5 or not b[-5]["c"]:
        return None
    coin_1h = b[-1]["c"] / b[-5]["c"] - 1
    if p.get("need_lag", True) and coin_1h > s1:
        return None
    return nd + s1


def flush_bounce(m, p):
    """Claude review 2026-12-09, from Grok's 3-year finding (only big, fast flushes pay: a 3-day drop of 15%+ held
    for days) and our 2-year check (drop bounces have a real entry edge, mostly in falling markets). Our own rule:
    the coin fell flush_pct+ over the last 3 finished days (daily closes, so no peeking), and now a candle turns up
    on fb_vol x normal volume while the price is still within max_rebound of its 12-hour low (not chasing a bounce
    that already ran). Meant to be held for days with a fixed target. As a short: a 3-day rip turning down."""
    r3 = _ctx(m).get("ret3")
    if r3 is None or r3 > -p.get("flush_pct", 0.15):
        return None
    b = m["b15"]
    if len(b) < 21 or not _turning_up(m):
        return None
    low = min(x["l"] for x in b[-48:])
    if low <= 0 or b[-1]["c"] / low - 1 > p.get("max_rebound", 0.06):
        return None
    avg = sum(x["v"] for x in b[-21:-1]) / 20
    if avg <= 0 or b[-1]["v"] < p.get("fb_vol", 1.0) * avg * m["frac"]:
        return None
    return -r3 * 100


# ---------- support, resistance and double/triple bottoms (Brandon, 2026-12-10: "have we tested triple bottoms or
# support and resistance? maybe different variations of them"). Levels come from swing lows and highs in finished
# candles only (a swing needs lvl_swing finished candles on each side), on whatever chart the strategy reads.
# As a short every candle is flipped, so a bottom becomes a top and support becomes resistance.
def _swings(b, w, low=True):
    out = []
    for i in range(w, len(b) - w):
        x = b[i]["l"] if low else b[i]["h"]
        near = b[i - w:i + w + 1]
        if (low and all(x <= c["l"] for c in near)) or (not low and all(x >= c["h"] for c in near)):
            if not out or i - out[-1] > w:              # one per dip or peak
                out.append(i)
    return out


def _level(points, tol, need):
    """points: [(index, price)]. The price level touched by the most points (within tol), the latest on a tie:
    (level, [indexes]) or None if fewer than `need` touch it."""
    best = None
    for i, x in points:
        grp = [(j, y) for j, y in points if abs(y / x - 1) <= tol]
        key = (len(grp), max(j for j, _ in grp))
        if best is None or key > best[0]:
            best = (key, grp)
    if not best or best[0][0] < need:
        return None
    grp = best[1]
    return sum(y for _, y in grp) / len(grp), sorted(j for j, _ in grp)


def levels(m, p):
    """Modes (lvl_mode):
      bottom    double (lvl_touches 2) or triple (3) bottom: earlier swing lows at about the same price with a real
                rally between them, and now the price tests that level again and the candle turns up
      neckline  the classic confirmation: after a double/triple bottom, the close breaks above the highest high
                between the bottoms
      break     the close breaks above a resistance level that stopped the price lvl_touches+ times, on volume
      retest    a resistance level broken in the last lvl_recent candles is now being tested from above (old
                resistance becomes support) and the candle turns up
      support   the price tests a level touched lvl_touches+ times by swing lows or highs and the candle turns up
    Score: the number of touches."""
    b = m["b15"]
    w, n, tol = p.get("lvl_swing", 3), p.get("lvl_touches", 3), p.get("lvl_tol", 0.012)
    # the line can be drawn on a bigger chart (lvl_chart: 4-hour or daily candles, finished ones only) than the one the
    # strategy trades on, the way chartists mark levels on the daily chart and enter on the hourly one
    src = m.get("_lvl") if p.get("lvl_chart") else b[:-1]
    hist = (src or [])[-p.get("lvl_look", 60):]
    if len(hist) < 2 * w + 6 or len(b) < 22:
        return None
    last, mode = b[-1], p.get("lvl_mode", "bottom")
    lows = [(i, hist[i]["l"]) for i in _swings(hist, w, True)]
    highs = [(i, hist[i]["h"]) for i in _swings(hist, w, False)]
    if mode in ("bottom", "neckline"):
        lv = _level(lows, tol, n - 1 if mode == "bottom" else n)
        if not lv:
            return None
        L, idx = lv
        if max(x["h"] for x in hist[idx[0]:]) < L * (1 + p.get("lvl_rally", 0.03)):
            return None                                # no real rally between the bottoms: just a flat range
        if mode == "bottom":
            if not (L * (1 - tol) <= last["l"] <= L * (1 + tol) and last["c"] > L and _turning_up(m)):
                return None
            return float(len(idx) + 1)
        neck = max(x["h"] for x in hist[idx[0]:idx[-1] + 1])
        if not (last["c"] > neck >= b[-2]["c"]) or len(hist) - idx[-1] > p.get("lvl_recent", 24):
            return None
        return float(len(idx))
    if mode in ("break", "retest"):
        lv = _level(highs, tol, n)
        if not lv:
            return None
        R, idx = lv
        if mode == "break":
            if not (last["c"] > R * (1 + tol / 2) and b[-2]["c"] <= R):
                return None
            avg = sum(x["v"] for x in b[-21:-1]) / 20      # volume measured on the chart it trades on
            if avg <= 0 or last["v"] < p.get("lvl_vol", 1.0) * avg * m["frac"]:
                return None
            return float(len(idx))
        k = p.get("lvl_recent", 12)
        since = hist[max(idx[-1] + 1, len(hist) - k):]
        crossed = [i for i, x in enumerate(since) if x["c"] > R * (1 + tol / 2)]
        if not crossed or any(x["c"] < R * (1 - tol) for x in since[crossed[0]:]):
            return None                                # never broke out, or fell back through it
        if not (last["l"] <= R * (1 + tol) and last["c"] > R and _turning_up(m)):
            return None
        return float(len(idx))
    if mode == "support":
        lv = _level(lows + highs, tol, n)
        if not lv:
            return None
        L, idx = lv
        if not (L * (1 - tol) <= last["l"] <= L * (1 + tol) and last["c"] > L and _turning_up(m)):
            return None
        return float(len(idx))
    return None


def sr_rules(m, p):
    """Support, resistance and trend lines by Brandon's rules (bot/lab/sr.py, docs/sr-rules.md), drawn on the
    lvl_chart candles (finished ones only)."""
    from bot.lab import sr
    return sr.signal(m, p, m.get("_lvl") or m["b15"][:-1])


# NYSE full-day closures 2020-2027 (published years ahead, so using them is no peek at the future; 2020-23 added
# 2026-12-10 for the deep check)
NYSE_HOLIDAYS = frozenset("""
2020-01-01 2020-01-20 2020-02-17 2020-04-10 2020-05-25 2020-07-03 2020-09-07 2020-11-26 2020-12-25
2021-01-01 2021-01-18 2021-02-15 2021-04-02 2021-05-31 2021-07-05 2021-09-06 2021-11-25 2021-12-24
2022-01-17 2022-02-21 2022-04-15 2022-05-30 2022-06-20 2022-07-04 2022-09-05 2022-11-24 2022-12-26
2023-01-02 2023-01-16 2023-02-20 2023-04-07 2023-05-29 2023-06-19 2023-07-04 2023-09-04 2023-11-23 2023-12-25
2024-01-01 2024-01-15 2024-02-19 2024-03-29 2024-05-27 2024-06-19 2024-07-04 2024-09-02 2024-11-28 2024-12-25
2025-01-01 2025-01-09 2025-01-20 2025-02-17 2025-04-18 2025-05-26 2025-06-19 2025-07-04 2025-09-01 2025-11-27 2025-12-25
2026-01-01 2026-01-19 2026-02-16 2026-04-03 2026-05-25 2026-06-19 2026-07-03 2026-09-07 2026-11-26 2026-12-25
2027-01-01 2027-01-18 2027-02-15 2027-03-26 2027-05-31 2027-06-18 2027-07-05 2027-09-06 2027-11-25 2027-12-24
""".split())


def nyse_open_day(d):
    """d: a date in New York. Weekdays except NYSE holidays (half days count as trading days)."""
    return d.weekday() < 5 and d.isoformat() not in NYSE_HOLIDAYS


def _close_at(b15, end):
    """Close of the 15-minute candle that ends at `end` (UTC datetime), or None if it's missing."""
    from datetime import datetime, timedelta
    want = end - timedelta(minutes=15)
    for b in reversed(b15[-12:]):
        t = datetime.fromisoformat(str(b["t"]).replace("Z", "+00:00"))
        if t == want:
            return b["c"]
        if t < want:
            return None
    return None


def us_close_move(m, p):
    """For us_close_fade: (coin's real move, Bitcoin's real move) over the hour to at_hour_et:00 New York time, measured
    at the close of the candle ending then, or None if it isn't that moment, not an NYSE day or a candle is missing.
    Shorts see upside-down prices: the moves are turned back into real-price terms here."""
    from datetime import datetime, time, timedelta, timezone
    from zoneinfo import ZoneInfo
    now, b, bb = m.get("now"), m.get("b15") or [], m.get("btc_b15") or []
    if now is None or now.minute or len(b) < 5 or len(bb) < 5:
        return None
    et = ZoneInfo("America/New_York")
    day = now.astimezone(et).date()
    end = datetime.combine(day, time(int(p.get("at_hour_et", 16))), tzinfo=et).astimezone(timezone.utc)
    if now != end or not nyse_open_day(day):
        return None
    # the candle ending at `end` must be finished: either a later candle has started (the live lab may already hold
    # the first seconds of the next one) or it is the last candle and fully closed
    last = datetime.fromisoformat(str(b[-1]["t"]).replace("Z", "+00:00"))
    if last < end - timedelta(minutes=15) or (last == end - timedelta(minutes=15) and m.get("frac", 1.0) < 1.0):
        return None
    c1, c0 = _close_at(b, end), _close_at(b, end - timedelta(hours=1))
    k1, k0 = _close_at(bb, end), _close_at(bb, end - timedelta(hours=1))
    if not (c1 and c0 and k1 and k0):
        return None
    w, wb = c1 / c0 - 1, k1 / k0 - 1
    if (p.get("side") == "short") != bool(p.get("flip")):          # upside-down prices: back to real moves
        w, wb = 1 / (1 + w) - 1, 1 / (1 + wb) - 1
    return w, wb


def us_close_fade(m, p):
    """Panel idea 2026-12-09 (rule frozen before testing): US-hours selling or buying (ETF flows, desks squaring up
    before the US close) pushes the big coins away from fair value in the last hour, and it partly comes back after.
    At the close of the candle ending at_hour_et:00 New York time (16 = the US close; 11 and 2 are placebos) on NYSE
    days, for the coins in p["coins"]: buys when the coin fell w_min+ in that hour and Bitcoin fell b_min+; as a short,
    sells when both rose that much. Stop: stop_move_x x the hour's move, within stop_min-stop_max (see stop_pct)."""
    if p.get("coins") and m.get("symbol") not in p["coins"]:
        return None
    mv = us_close_move(m, p)
    if mv is None:
        return None
    w, wb = mv
    wmin, bmin = p.get("w_min", 0.01), p.get("b_min", 0.004)
    if (p.get("side") == "short") != bool(p.get("flip")):
        hit = w >= wmin and wb >= bmin
    else:
        hit = w <= -wmin and wb <= -bmin
    return abs(w) * 100 if hit else None


def us_close_stop(m, p):
    """us_close_fade's stop distance for this trade: stop_move_x x the hour's move, within stop_min-stop_max."""
    mv = us_close_move(m, p)
    if mv is None:
        return None
    return min(max(p.get("stop_move_x", 1.5) * abs(mv[0]), p["stop_min"]), p["stop_max"])


# ---------- Claude review 2026-12-11
def _flush(m, p):
    """The selling climax behind capitulation (finished candles only): (top, low, climax volume / median volume), or
    None. top = the highest high of the last cap_look finished candles, low = the lowest low after it; the fall must be
    cap_drop+, the low no more than cap_recent candles ago, and the low candle (or one of the 2 before it) must have
    traded cap_vol x the window's median volume."""
    b = m["b15"]
    win = b[-int(p.get("cap_look", 48)) - 1:-1]
    if len(win) < 12 or len(b) < 22:
        return None
    i_top = max(range(len(win)), key=lambda i: (win[i]["h"], i))
    i_low = min(range(i_top, len(win)), key=lambda i: (win[i]["l"], -i))
    top, low = win[i_top]["h"], win[i_low]["l"]
    if top <= 0 or low <= 0 or low / top - 1 > -p.get("cap_drop", 0.10):
        return None
    if len(win) - 1 - i_low > p.get("cap_recent", 4):
        return None
    vols = sorted(x["v"] for x in win)
    med = vols[len(vols) // 2]
    climax = max(x["v"] for x in win[max(0, i_low - 2):i_low + 1])
    if med <= 0 or climax < p.get("cap_vol", 3.0) * med:
        return None
    return top, low, climax / med


def capitulation(m, p):
    """Selling climax (Claude review 2026-12-11). Both labs found that only big, fast flushes have a real bounce (Grok's
    3-year and raw-signal tests, our 2-year and deep checks: drop-bounce entries beat random ones), but our two bounce
    families sit at the ends: drop_bounce looks at the last 2 hours, flush_bounce at 3 finished days. This one looks at
    the hours in between (cap_look candles, 12 hours on 15-minute candles, 2 days on 1-hour ones) and adds what a real
    capitulation looks like: a cap_drop+ fall ending in a volume climax (cap_vol x the median volume). It buys the first
    up candle after it, while the low still holds and the price is within max_rebound of it. Grok's crash-basket study:
    the bounce gives its gain back between 24 and 48 hours, so it is meant for short holds with a fixed target.
    As a short: a blow-off top on climax volume that turns down."""
    f = _flush(m, p)
    if f is None:
        return None
    top, low, ratio = f
    last = m["b15"][-1]
    if not _turning_up(m) or last["l"] < low or last["c"] / low - 1 > p.get("max_rebound", 0.05):
        return None
    return (1 - low / top) * 100 + ratio / 10


def capitulation_stop(m, p):
    """capitulation's stop: just under the climax low (stop_move_x x the distance to it, +0.3%), within stop_min-stop_max."""
    f = _flush(m, p)
    c = m["b15"][-1]["c"]
    if f is None or c <= 0:
        return None
    return min(max(p.get("stop_move_x", 1.0) * (c / f[1] - 1) + 0.003, p["stop_min"]), p["stop_max"])


def btc_lead(m, p):
    """Bitcoin leads, the laggard follows (Claude review 2026-12-11, idea from Grok's order-flow research, where
    "BTC leads alts" is the one rule still showing an edge: +0.17% at 15 minutes, t 2.7, 23 windows; our own code and
    settings). Gets in before the move instead of after it: when Bitcoin rose lead_btc+ over the last lead_bars candles
    (the forming one counts, both measured to the same moment) and this coin moved no more than lag_frac of that, buys
    the coin before it catches up. lead_turn: only once the coin's own candle is up. Never trades Bitcoin itself.
    As a short: Bitcoin fell and the coin hasn't followed yet."""
    if m.get("symbol") == "BTC/USD" or (p.get("coins") and m.get("symbol") not in p["coins"]):
        return None
    b, bb, k = m["b15"], m.get("btc_b15") or [], int(p.get("lead_bars", 2))
    if len(b) < k + 2 or len(bb) < k + 2 or b[-1]["t"] != bb[-1]["t"] or b[-k - 1]["t"] != bb[-k - 1]["t"]:
        return None                                    # not the same candles: no comparison
    if b[-k - 1]["c"] <= 0 or bb[-k - 1]["c"] <= 0:
        return None
    btc, coin = bb[-1]["c"] / bb[-k - 1]["c"] - 1, b[-1]["c"] / b[-k - 1]["c"] - 1
    if btc < p.get("lead_btc", 0.008) or coin > p.get("lag_frac", 0.4) * btc:
        return None
    if p.get("lead_turn") and b[-1]["c"] <= b[-1]["o"]:
        return None
    return (btc - coin) * 100


FAMILIES = {"breakout": breakout, "rsi_dip": rsi_dip, "ema_cross": ema_cross, "vol_spike": vol_spike,
            "momentum": momentum, "drop_bounce": drop_bounce, "random": random_entry, "early_signs": early_signs,
            "smart_money": smart_money, "trend_daily": trend_daily, "strength": strength,
            "crowded_fade": crowded_fade, "fear_buy": fear_buy, "stocks_follow": stocks_follow,
            "us_close_fade": us_close_fade, "flush_bounce": flush_bounce, "levels": levels, "sr": sr_rules,
            "capitulation": capitulation, "btc_lead": btc_lead}
# families that set each trade's own stop distance (engine.step), and that need Bitcoin's candles in the snapshot
STOPS = {"us_close_fade": us_close_stop, "capitulation": capitulation_stop}
NEEDS_BTC = {"us_close_fade", "btc_lead"}
