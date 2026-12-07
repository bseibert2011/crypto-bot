"""The strategies the lab tests side by side. Each starts with $500 of play money and follows the same
house rules as the contest bot (2 trades at a time, 40% each, half of profits to the vault, $250 floor,
10% daily pause, same fees and slippage). Only the entry idea, how often it looks, or the exit settings differ.

check_every: minutes between looks for new buys. 15 = only when a 15-minute candle closes (the contest bot);
5 or 1 = also while the candle is still forming, so it can jump in sooner.
Exits are handled the same way for all: stop checks between looks, trailing stop on new highs.
"""

VARIANTS = [
    {"id": "A", "name": "Current bot", "family": "breakout", "check_every": 15, "set": {},
     "about": "Breakout to a 20-candle high on 2x volume, hourly trend up, Bitcoin not falling. Looks every 15 min."},
    {"id": "B", "name": "Current bot, looks every 5 min", "family": "breakout", "check_every": 5, "set": {},
     "about": "Same rules, but can buy while the 15-minute candle is still forming."},
    {"id": "C", "name": "Current bot, looks every 1 min", "family": "breakout", "check_every": 1, "set": {},
     "about": "Same rules, checked every minute. Live lab only (past data is in 5-minute steps)."},
    {"id": "D", "name": "Looser breakout", "family": "breakout", "check_every": 15,
     "set": {"breakout_lookback": 12, "vol_mult": 1.5},
     "about": "12-candle high on 1.5x volume. More trades, more noise."},
    {"id": "E", "name": "Looser breakout, every 5 min", "family": "breakout", "check_every": 5,
     "set": {"breakout_lookback": 12, "vol_mult": 1.5},
     "about": "Looser breakout, can buy mid-candle."},
    {"id": "F", "name": "Breakout, no filters", "family": "breakout", "check_every": 15,
     "set": {"use_trend": False, "use_btc_filter": False},
     "about": "Breakout on volume without the hourly-trend or Bitcoin checks."},
    {"id": "G", "name": "Buy the dip", "family": "rsi_dip", "check_every": 15, "set": {"rsi_max": 30},
     "about": "Hourly trend up, but the 15-minute chart is oversold (RSI under 30) and starting to bounce."},
    {"id": "H", "name": "Moving-average cross", "family": "ema_cross", "check_every": 15, "set": {},
     "about": "Fast average (9) crosses above slow average (21) on 15-min candles, hourly trend up."},
    {"id": "I", "name": "Volume spike", "family": "vol_spike", "check_every": 5,
     "set": {"spike_pct": 0.03, "spike_vol": 3.0},
     "about": "A candle up 3%+ on 3x volume, Bitcoin not falling. Looks every 5 min."},
    {"id": "J", "name": "Current entries, tight exits", "family": "breakout", "check_every": 15,
     "set": {"trail_start_r": 1.0, "trail_atr": [[0.0, 2.0], [0.10, 2.5], [0.25, 3.0]], "time_stop_hours": 8},
     "about": "Same buys; takes profit sooner with a closer trailing stop and gives up after 8 hours."},
    {"id": "K", "name": "Current entries, wide exits", "family": "breakout", "check_every": 15,
     "set": {"stop_atr": 3.0, "stop_max": 0.15, "trail_atr": [[0.0, 4.0], [0.10, 5.0], [0.25, 6.0]],
             "time_stop_hours": 48},
     "about": "Same buys; more room to swing before stopping out, holds runners longer."},
]


def params_for(variant, base):
    p = dict(base)
    p.update(variant["set"])
    return p
