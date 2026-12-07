"""Entry ideas the lab can test. Each takes a market snapshot for one coin and returns a score (bigger = better)
or None.

snapshot keys: b15 (recent 15-min candles, oldest first; the last one may still be forming),
frac (how much of that last candle has happened, 1.0 = finished), trend (hourly close above its 50-hour
average; None = not enough history), btc_4h (Bitcoin's change over 4 hours, or None), btc_trend (Bitcoin's
hourly close above its 200-hour average; None = not enough history).
"""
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
    if len(b) < 20 or m["trend"] is not True or not _btc_ok(m, p):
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
    if len(b) < 40 or m["trend"] is not True or not _btc_ok(m, p):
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


FAMILIES = {"breakout": breakout, "rsi_dip": rsi_dip, "ema_cross": ema_cross, "vol_spike": vol_spike}
