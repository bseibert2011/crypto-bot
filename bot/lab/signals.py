"""Entry ideas the lab can test. Each takes a market snapshot for one coin and returns a score (bigger = better)
or None.

snapshot keys: b15 (recent 15-min candles, oldest first; the last one may still be forming),
frac (how much of that last candle has happened, 1.0 = finished), trend (hourly close above its 50-hour
average; None = not enough history), btc_4h (Bitcoin's change over 4 hours, or None), btc_trend (Bitcoin's
hourly close above its 200-hour average; None = not enough history).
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
    if not b:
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


FAMILIES = {"breakout": breakout, "rsi_dip": rsi_dip, "ema_cross": ema_cross, "vol_spike": vol_spike,
            "momentum": momentum, "drop_bounce": drop_bounce, "random": random_entry, "early_signs": early_signs,
            "smart_money": smart_money, "trend_daily": trend_daily, "strength": strength,
            "crowded_fade": crowded_fade, "fear_buy": fear_buy, "stocks_follow": stocks_follow}
