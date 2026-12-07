"""Momentum breakout entries and exit-stop math."""
from bot.indicators import atr, ema


def entry_signal(bars15, bars1h, btc_change_4h, p):
    """bars15/bars1h: completed bars, oldest first. Returns signal details or None."""
    n = p["breakout_lookback"]
    if len(bars15) < n + 2 or len(bars1h) < p["trend_ema_1h"]:
        return None
    if btc_change_4h is not None and btc_change_4h < p["btc_4h_min_change"]:
        return None
    last, prior = bars15[-1], bars15[-n - 1:-1]
    if last["c"] <= max(b["h"] for b in prior):
        return None
    avg_vol = sum(b["v"] for b in prior) / n
    if avg_vol <= 0 or last["v"] < p["vol_mult"] * avg_vol:
        return None
    closes = [b["c"] for b in bars1h]
    if closes[-1] <= ema(closes, p["trend_ema_1h"]):
        return None
    return {"close": last["c"], "vol_ratio": round(last["v"] / avg_vol, 4),
            "atr": atr(bars15, p["atr_period"]), "bar": last["t"]}


def initial_stop(entry, atr_value, p):
    dist = p["stop_atr"] * atr_value / entry if atr_value else p["stop_max"]
    dist = min(max(dist, p["stop_min"]), p["stop_max"])
    return entry * (1 - dist)


def trail_multiple(gain, p):
    k = p["trail_atr"][0][1]
    for threshold, mult in p["trail_atr"]:
        if gain >= threshold:
            k = mult
    return k
