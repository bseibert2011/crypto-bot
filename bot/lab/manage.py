"""The lab's daily job (GitHub workflow "lab daily"): invent new strategies, test them, keep the good ones.

    python -m bot.lab.manage

1. Makes 30 new random strategies (different entry ideas, settings, timing and exits).
2. Replays the last 90 days of real prices through them and through every active strategy.
3. Adds the ones that clearly made money to the live lab (and, if none did, the single most promising one, so new
   ideas keep rotating in).
4. Retires live strategies that are clearly losing, using their live results (lab/live-summary.json) and the
   past-price test. Strategy A (the contest bot's rules) is the yardstick and is never retired.
5. Writes lab/strategies.json (the live lab picks it up within 15 minutes), lab/changes.json (what changed and
   why) and lab/backtest/ (today's test).

It never changes the contest bot. Brandon approved the lab running itself, 2026-12-07.
"""
import json
import random
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot.data import market_data
from bot.lab.backtest import WARMUP_DAYS, fetch_history, run_backtest, run_parallel, write_report
from bot.lab import moves, rawsignals, sessions
from bot.lab.engine import aggregate, iso
from bot.lab.variants import YARDSTICK, params_for

ROOT = Path(__file__).resolve().parent.parent.parent
DAYS = 90
NEW_PER_DAY = 40
MAX_ACTIVE = 90          # Brandon wants lots of data: many strategies trading side by side
RETIRED_KEPT = 150

# a strategy is added straight away if its 90-day test shows all of these
PROMOTE = {"closed": 30, "profit_factor": 1.2, "max_drawdown_pct": -30.0}
# otherwise the best new ideas still get a live trial if they beat strategy A by this many points and made money
# (panel 2026-12-09: A stops trading after its cash floor, so "beat A" alone let in losers: 12 of 13 trials lost)
EXPLORE_BEAT_A = 5.0
EXPLORE_MIN_PF = 1.0
EXPLORE_MIN_TRADES = 15
EXPLORE_PER_DAY = 4
# versions learned from the same 90 days (big-move study, learned exits/entries/hours/moods/flips/deploy, sweeps) must
# also hold up on the last 30 days on their own: trades opened there made money, profit factor 1.2+, 10+ trades
DERIVED = ("study", "learned", "sweep")
CHECK_MIN_PF = 1.2
CHECK_MIN_TRADES = 10
# live retirement
RETIRE_MIN_DAYS = 7
RETIRE_MIN_TRADES = 8
RETIRE_BEHIND_A = 3.0
RETIRE_BIG_LOSS = -50.0     # room to lose: only a strategy that halved its money is cut for that alone


NO_CHART = {"early_signs", "smart_money", "us_close_fade", "random", "trend_daily", "btc_lead"}   # chart size means nothing to these


LEVEL_WORDS = {
    "bottom": lambda n: (f"{'Triple' if n >= 3 else 'Double'} bottom",
                         f"after {n - 1} earlier swing lows at about the same price with a 3%+ rally between them, buys "
                         "when the price tests that level again and the candle turns up"),
    "neckline": lambda n: (f"{'Triple' if n >= 3 else 'Double'}-bottom neckline break",
                           f"after {n} swing lows at about the same price, buys when the close breaks above the highest "
                           "high between them (the classic confirmation)"),
    "break": lambda n: (f"Resistance break ({n}+ touches)",
                        f"buys when the close breaks above a price level that stopped the rise {n}+ times, on volume"),
    "retest": lambda n: (f"Breakout retest ({n}+ touches)",
                         f"after the close broke above a level that stopped the rise {n}+ times, buys when the price comes "
                         "back to it from above and the candle turns up (old resistance as new support)"),
    "support": lambda n: (f"Support bounce ({n}+ touches)",
                          f"buys when the price tests a level touched {n}+ times by swing lows or highs and the candle "
                          "turns up"),
}


def levels_strategy(r, sid, today, mode=None, touches=None, chart=None):
    """Support/resistance and double/triple-bottom ideas (Brandon, 2026-12-10)."""
    mode = mode or r.choice(list(LEVEL_WORDS))
    n = touches or (r.choice((2, 3)) if mode in ("bottom", "neckline") else r.choice((2, 3, 4)))
    st = {"lvl_mode": mode, "lvl_touches": n, "lvl_swing": r.choice((2, 3, 4, 5)), "lvl_tol": r.choice((0.006, 0.01, 0.015, 0.02)),
          "lvl_look": r.choice((40, 50, 60)), "lvl_rally": r.choice((0.02, 0.03, 0.05)), "lvl_recent": r.choice((8, 12, 24)),
          "lvl_vol": r.choice((1.0, 1.5, 2.0)), "use_btc_filter": False,
          "stop_atr": round(r.uniform(1.5, 3.5), 1), "stop_min": 0.01, "stop_max": round(r.uniform(0.06, 0.15), 2)}
    if mode in ("bottom", "retest", "support"):          # bounces: fixed target (bounce trades suit fixed targets)
        st.update(take_profit_r=r.choice((1.5, 2.0, 3.0)), trail_start_r=99, time_stop_hours=r.choice((24, 48, 96)),
                  time_stop_min_gain=1.0)
        ex = f"stop {st['stop_atr']} ATR, sells at {st['take_profit_r']}x the risk or after {st['time_stop_hours']}h"
    else:                                                # breakouts: let it run with a trailing stop
        k = round(r.uniform(2.5, 5.0), 1)
        st.update(trail_start_r=round(r.uniform(0.8, 2.0), 1), trail_atr=[[0.0, k], [0.10, k + 1], [0.25, k + 2]],
                  time_stop_hours=r.choice((48, 96, 168)), time_stop_min_gain=0.0)
        ex = f"stop {st['stop_atr']} ATR, trails at {k} ATR from {st['trail_start_r']}x the risk, out after {st['time_stop_hours']}h"
    if chart:
        st["chart"] = chart
    lc = r.choice((None, None, 240, 1440))            # sometimes draw the line on the 4-hour or daily chart
    if lc and lc > (chart or 15):
        st["lvl_chart"] = lc
    title, words = LEVEL_WORDS[mode](n)
    cw = {60: " · 1-hour chart", 240: " · 4-hour chart"}.get(chart, "")
    return {"id": sid, "name": f"{title}{cw} · 15m", "family": "levels", "check_every": 15, "set": st,
            "about": (f"{words[0].upper()}{words[1:]}; levels from swing points over the last {st['lvl_look']} "
                      f"{ {240: '4-hour ', 1440: 'daily '}.get(st.get('lvl_chart'), '') }candles, "
                      f"{st['lvl_tol'] * 100:.1f}% apart at most; {ex}. As a short it is the same upside down (a double top, "
                      "a support break)."),
            "origin": "search", "added": today, "status": "candidate"}


SR_WORDS = {"zone_bounce": "Support zone bounce", "zone_break": "Resistance zone break (2 closes beyond)",
            "flip_retest": "Role-reversal retest", "trend_bounce": "Uptrend-line bounce", "trend_break": "Downtrend-line break"}


def sr_strategy(r, sid, today):
    """Support/resistance and trend lines by Brandon's rules (docs/sr-rules.md, bot/lab/sr.py), random settings."""
    mode = r.choice(list(SR_WORDS))
    lc = r.choice((60, 240, 1440))
    st = {"sr_mode": mode, "sr_touches": r.choice((2, 3)), "lvl_chart": lc, "chart": 60, "lvl_look": 200,
          "lvl_recent": r.choice((12, 24, 48)), "use_btc_filter": False, "stop_atr": round(r.uniform(1.5, 3.5), 1),
          "stop_min": 0.01, "stop_max": round(r.uniform(0.06, 0.15), 2)}
    if mode in ("zone_break", "trend_break"):
        k = round(r.uniform(2.5, 5.0), 1)
        st.update(trail_start_r=round(r.uniform(0.8, 2.0), 1), trail_atr=[[0.0, k], [0.10, k + 1], [0.25, k + 2]],
                  time_stop_hours=r.choice((48, 96, 168)), time_stop_min_gain=0.0)
    else:
        st.update(take_profit_r=r.choice((1.5, 2.0, 3.0)), trail_start_r=99, time_stop_hours=r.choice((24, 48, 96)),
                  time_stop_min_gain=1.0)
    cname = {60: "1-hour", 240: "4-hour", 1440: "daily"}[lc]
    return {"id": sid, "name": f"{SR_WORDS[mode]} (Brandon's rules), lines on {cname} chart · 15m", "family": "sr",
            "check_every": 15, "set": st,
            "about": (f"{SR_WORDS[mode]} by Brandon's support/resistance rules (docs/sr-rules.md): pivots with N candles "
                      f"each side, zones 0.5 ATR wide with {st['sr_touches']}+ touches, log-scale trend lines; lines drawn on "
                      f"the {cname} chart (200 candles), entries on the 1-hour chart."),
            "origin": "search", "added": today, "status": "candidate"}


def capitulation_strategy(r, sid, today):
    """Selling-climax bounces (Claude review 2026-12-11, signals.capitulation): a big fall over the last hours ending
    in a volume climax, then the first up candle. Short holds with a fixed target: Grok's crash-basket study found the
    bounce gives its gain back between 24 and 48 hours."""
    ch = r.choice((15, 15, 60))
    st = {"cap_look": r.choice((24, 32, 48)) if ch == 15 else r.choice((12, 24, 36)),
          "cap_drop": round(r.uniform(0.06, 0.18), 3), "cap_recent": r.choice((2, 4, 6)),
          "cap_vol": round(r.uniform(2.0, 5.0), 1), "max_rebound": r.choice((0.03, 0.05, 0.08)),
          "stop_move_x": r.choice((1.0, 1.0, 1.5)), "stop_atr": 2.5, "stop_min": 0.015,
          "stop_max": round(r.uniform(0.08, 0.15), 2), "take_profit_r": r.choice((1.0, 1.5, 2.0, 2.5)),
          "trail_start_r": 99, "time_stop_hours": r.choice((6, 12, 24, 24)), "time_stop_min_gain": 1.0}
    if ch != 15:
        st["chart"] = ch
    hrs = st["cap_look"] * ch / 60
    cw = " · 1-hour chart" if ch == 60 else ""
    return {"id": sid, "name": f"Selling climax: -{st['cap_drop'] * 100:.0f}% in {hrs:g}h on {st['cap_vol']}x volume{cw} · 15m",
            "family": "capitulation", "check_every": 15, "set": st,
            "about": (f"After a {st['cap_drop'] * 100:.0f}%+ fall within the last {hrs:g} hours that ended in a volume climax "
                      f"({st['cap_vol']}x the usual volume, low within the last {st['cap_recent']} candles), buys the first "
                      f"up candle while the low holds and the price is within {st['max_rebound'] * 100:.0f}% of it; stop just "
                      f"under the climax low (max {st['stop_max'] * 100:.0f}%), sells at {st['take_profit_r']}x the risk or "
                      f"after {st['time_stop_hours']}h. As a short: a blow-off top on climax volume that turns down."),
            "origin": "search", "added": today, "status": "candidate"}


def btc_lead_strategy(r, sid, today):
    """Bitcoin leads, laggards follow (Claude review 2026-12-11, signals.btc_lead): buys a coin that hasn't yet
    followed Bitcoin's move. Short holds: a catch-up is over in minutes to hours or not at all."""
    st = {"lead_bars": r.choice((1, 2, 3, 4)), "lead_btc": round(r.uniform(0.004, 0.015), 4),
          "lag_frac": r.choice((0.0, 0.25, 0.4, 0.6)), "lead_turn": r.random() < 0.5,
          "stop_atr": round(r.uniform(1.5, 3.0), 1), "stop_min": 0.01, "stop_max": round(r.uniform(0.04, 0.10), 2)}
    if r.random() < 0.6:
        st.update(take_profit_r=r.choice((1.0, 1.5, 2.0)), trail_start_r=99, time_stop_hours=r.choice((1, 2, 4, 8)),
                  time_stop_min_gain=1.0)
        ex = f"sells at {st['take_profit_r']}x the risk or after {st['time_stop_hours']}h"
    else:
        k = round(r.uniform(2.0, 4.0), 1)
        st.update(trail_start_r=round(r.uniform(0.5, 1.5), 1), trail_atr=[[0.0, k], [0.10, k + 1], [0.25, k + 2]],
                  time_stop_hours=r.choice((4, 8, 12)), time_stop_min_gain=round(r.uniform(0.0, 0.02), 3))
        ex = f"trails at {k} ATR from {st['trail_start_r']}x the risk, gives up after {st['time_stop_hours']}h"
    every = r.choice((5, 15))
    mins = st["lead_bars"] * 15
    return {"id": sid, "name": f"Bitcoin leads: BTC +{st['lead_btc'] * 100:.1f}% in {mins} min, coin lagging · {every}m",
            "family": "btc_lead", "check_every": every, "set": st,
            "about": (f"When Bitcoin rose {st['lead_btc'] * 100:.1f}%+ over the last {mins} minutes and the coin moved no "
                      f"more than {st['lag_frac'] * 100:.0f}% of that, buys the coin before it catches up"
                      + (" (once its own candle is up)" if st["lead_turn"] else "") + f"; stop {st['stop_atr']} ATR (max "
                      f"{st['stop_max'] * 100:.0f}%), {ex}. Idea from Grok's order-flow research (Bitcoin leads alts), our "
                      "own rule. As a short: Bitcoin fell and the coin hasn't yet."),
            "origin": "search", "added": today, "status": "candidate"}


def random_strategy(r, sid, today):
    s = _random_strategy(r, sid, today)
    rl = random.Random(f"levels|{sid}|{today}")   # its own dice: ~1 in 7 new ideas is a support/resistance idea
    if rl.random() < 0.15:
        s = sr_strategy(rl, sid, today) if rl.random() < 0.5 else levels_strategy(rl, sid, today)
    rn = random.Random(f"review1211|{sid}|{today}")   # its own dice too: ~1 in 7 is a selling-climax or Bitcoin-leads idea
    if rn.random() < 0.15:
        s = capitulation_strategy(rn, sid, today) if rn.random() < 0.5 else btc_lead_strategy(rn, sid, today)
    if s["family"] == "flush_bounce" and rn.random() < 0.35:     # Grok: the bounce gives its gain back after 24 h
        old = s["set"]["time_stop_hours"]
        s["set"]["time_stop_hours"] = 24
        s["about"] = s["about"].replace(f"or after {old}h", "or after 24h")
    if r.random() < 0.2:                       # only trade in some market moods (Bitcoin up / down / choppy)
        moods = sorted(r.sample(["up", "down", "chop"], r.randint(1, 2)), key=["up", "down", "chop"].index)
        s["set"]["regime"] = moods
        s["name"] += " · " + "/".join(moods) + " market"
        s["about"] += f" Only opens trades when the market is {' or '.join(moods)} (Bitcoin vs its 50-day average)."
    if r.random() < 0.15:                      # only trade some hours of the day
        hours = sorted(r.sample([k for k, *_ in sessions.SESSIONS], r.randint(1, 3)),
                       key=[k for k, *_ in sessions.SESSIONS].index)
        s["set"]["hours"] = hours
        s["name"] += " · " + ", ".join(sessions.NAMES[h].split(" (")[0] for h in hours) + " only"
        s["about"] += f" Only opens trades in {sessions.describe(hours)}."
    rc = random.Random(f"chart|{sid}|{today}")   # its own dice, so the other choices stay as they were
    if s["family"] not in NO_CHART and "chart" not in s["set"] and rc.random() < 0.3:   # read 1-hour or 4-hour candles (Brandon, 2026-12-09)
        ch = rc.choice((60, 240))
        s["set"]["chart"] = ch
        s["name"] += f" · {'1-hour' if ch == 60 else '4-hour'} chart"
        s["about"] += (f" Reads {'1-hour' if ch == 60 else '4-hour'} candles instead of 15-minute ones (its signal, stop "
                       "and trailing stop are measured on them).")
    rb = random.Random(f"breakeven|{sid}|{today}")   # its own dice too
    if rb.random() < 0.2:                      # stop moves to breakeven once the trade is up this many risk units
        be = rb.choice((0.75, 1.0, 1.5))       # (Claude review 2026-12-09: Grok's tape gave back 44% of its 1R-up trades)
        s["set"]["breakeven_r"] = be
        s["name"] += f" · breakeven after {be}R"
        s["about"] += (f" Once it is up {be}x its risk, the stop moves to the buy price (+0.3% for costs), so a "
                       "winner can't turn into a real loss.")
    if r.random() < 0.35:                      # bet on the price falling (a short, as a futures position)
        s["set"]["side"] = "short"
        for k in ("entry_order", "limit_offset", "limit_wait_min"):    # shorts use market orders
            s["set"].pop(k, None)
        s["name"] = "Short: " + s["name"].replace(", limit buys", "")
        s["about"] = ("Bets on the price falling (a short): the same idea upside down, so a breakout is a break "
                      "below the low and a dip is a spike. " + s["about"])
    return s


def _random_strategy(r, sid, today):
    fam = r.choices(["breakout", "vol_spike", "rsi_dip", "ema_cross", "momentum", "drop_bounce",
                     "trend_daily", "strength", "crowded_fade", "fear_buy", "stocks_follow", "us_close_fade",
                     "flush_bounce"],
                    [0.16, 0.11, 0.08, 0.07, 0.11, 0.08, 0.10, 0.09, 0.07, 0.07, 0.06, 0.06, 0.08])[0]
    every = r.choice([5, 15])
    s, words = {}, []
    btc_up = r.random() < 0.4
    if fam == "breakout":
        s["breakout_lookback"] = r.randint(6, 48)
        s["vol_mult"] = round(r.uniform(1.2, 4.0), 1)
        if r.random() < 0.25:
            s["use_trend"] = False
        if r.random() < 0.25:
            s["use_btc_filter"] = False
        title = f"Breakout {s['breakout_lookback']}-candle high, {s['vol_mult']}x volume"
        words.append(f"Buys a break above the {s['breakout_lookback']}-candle high on {s['vol_mult']}x normal volume"
                     + ("" if s.get("use_trend") is False else ", hourly trend up"))
    elif fam == "vol_spike":
        s["spike_pct"] = round(r.uniform(0.01, 0.06), 3)
        s["spike_vol"] = round(r.uniform(1.5, 5.0), 1)
        title = f"Volume spike +{s['spike_pct'] * 100:.1f}% on {s['spike_vol']}x volume"
        words.append(f"Buys a 15-minute candle up {s['spike_pct'] * 100:.1f}%+ on {s['spike_vol']}x volume")
    elif fam == "rsi_dip":
        s["rsi_max"] = r.randint(20, 35)
        title = f"Buy the dip, RSI under {s['rsi_max']}"
        words.append(f"Hourly trend up, buys when the 15-minute RSI is under {s['rsi_max']} and turning up")
    elif fam == "trend_daily":
        s["need_btc_up"] = r.random() < 0.7
        s.update(stop_atr=round(r.uniform(4, 8), 1), stop_max=round(r.uniform(0.12, 0.25), 2), trail_start_r=round(r.uniform(1, 3), 1))
        k = round(r.uniform(6, 12), 1)
        s["trail_atr"] = [[0.0, k], [0.10, k + 2], [0.25, k + 4]]
        s["time_stop_hours"] = r.choice([168, 240, 336])
        td = {x: s[x] for x in ("stop_atr", "stop_max", "trail_start_r", "trail_atr", "time_stop_hours")}
        title = "Daily trend: new 20-day high"
        words.append("Buys a coin that closed at a new 20-day high above its 50-day average"
                     + (", with Bitcoin not in a downtrend" if s["need_btc_up"] else "") + "; holds for days")
    elif fam == "strength":
        s["rank_min"] = round(r.uniform(0.7, 0.95), 2)
        s["need_turn"] = r.random() < 0.5
        s["time_stop_hours"] = r.choice([48, 96, 168])
        title = f"Strongest coins (top {round((1 - s['rank_min']) * 100)}% by 7 days)"
        words.append(f"Buys coins in the top {round((1 - s['rank_min']) * 100)}% of ours by 7-day change"
                     + (", on an up candle" if s["need_turn"] else ""))
    elif fam == "crowded_fade":
        s["fund_max"] = -round(r.uniform(0.000005, 0.00005), 6)
        title = f"Short squeeze: funding under {s['fund_max'] * 1e4:.2f} bp/h"
        words.append(f"Buys when shorts are crowded (funding {s['fund_max'] * 1e4:.2f} bp an hour or lower) and the price turns up")
    elif fam == "fear_buy":
        s["fng_max"] = r.randint(10, 35)
        title = f"Buy extreme fear (Fear & Greed under {s['fng_max']})"
        words.append(f"Buys when the Fear & Greed index is {s['fng_max']} or lower and the price turns up")
    elif fam == "stocks_follow":
        s["ndx_min"] = round(r.uniform(0.003, 0.015), 4)
        s["spx_min"] = round(r.uniform(0.0, 0.004), 4)
        s["need_lag"] = r.random() < 0.7
        title = f"Follow stocks: Nasdaq +{s['ndx_min'] * 100:.1f}% today"
        words.append(f"While the stock market is open: buys when the Nasdaq is up {s['ndx_min'] * 100:.1f}%+ today, the S&P 500 "
                     f"rose {s['spx_min'] * 100:.1f}%+ in the last hour and the coin turns up"
                     + (" but has lagged the stocks" if s["need_lag"] else ""))
    elif fam == "momentum":
        s["mom_bars"] = r.randint(1, 6)
        s["mom_pct"] = round(r.uniform(0.01, 0.05), 3)
        s["mom_vol"] = round(r.uniform(1.0, 3.0), 1)
        title = f"Momentum +{s['mom_pct'] * 100:.1f}% in {s['mom_bars']} candles"
        words.append(f"Buys a coin up {s['mom_pct'] * 100:.1f}%+ over the last {s['mom_bars']} candles and still rising, "
                     f"on {s['mom_vol']}x volume")
    elif fam == "drop_bounce":
        s["drop_bars"] = r.randint(2, 8)
        s["drop_pct"] = round(r.uniform(0.03, 0.10), 3)
        s["bounce_vol"] = round(r.uniform(1.0, 3.0), 1)
        title = f"Bounce after a {s['drop_pct'] * 100:.0f}% drop"
        words.append(f"After a {s['drop_pct'] * 100:.0f}%+ drop over {s['drop_bars']} candles, buys the first up candle "
                     f"on {s['bounce_vol']}x volume")
    elif fam == "us_close_fade":
        s["at_hour_et"] = 16
        s["w_min"] = round(r.uniform(0.006, 0.02), 3)
        s["b_min"] = round(r.uniform(0.0, 0.008), 4)
        if r.random() < 0.5:
            s["coins"] = ["BTC/USD", "ETH/USD", "SOL/USD", "XRP/USD"]
        title = f"US-close fade: coin -{s['w_min'] * 100:.1f}% in the last hour"
        words.append(f"At the 4 PM New York close on NYSE days, buys a coin that fell {s['w_min'] * 100:.1f}%+ in the last "
                     f"hour while Bitcoin fell {s['b_min'] * 100:.2f}%+" + (" (BTC, ETH, SOL, XRP only)" if s.get("coins") else ""))
    elif fam == "flush_bounce":
        s["flush_pct"] = round(r.uniform(0.08, 0.25), 3)
        s["max_rebound"] = r.choice([0.03, 0.06, 0.10])
        s["fb_vol"] = round(r.uniform(0.8, 2.5), 1)
        fb = {"stop_atr": round(r.uniform(4, 8), 1), "stop_min": 0.03, "stop_max": round(r.uniform(0.12, 0.25), 2),
              "take_profit_r": r.choice([1.5, 2.0, 2.5, 3.0]), "trail_start_r": 99,
              "time_stop_hours": r.choice([48, 96, 168]), "time_stop_min_gain": 1.0}
        title = f"Flush bounce: -{s['flush_pct'] * 100:.0f}% in 3 days"
        words.append(f"After a {s['flush_pct'] * 100:.0f}%+ fall over the last 3 days, buys the first up candle on "
                     f"{s['fb_vol']}x volume while still within {s['max_rebound'] * 100:.0f}% of its 12-hour low")
    else:
        title = "Moving-average cross"
        words.append("Buys when the 9 average crosses above the 21 on 15-minute candles")
    if fam in ("rsi_dip", "ema_cross") and r.random() < 0.4:
        s["use_trend"] = False
        title += ", any trend"
    if btc_up:
        s["btc_daily"] = True
        title += ", Bitcoin-up only"
        words.append("only while Bitcoin is above its 200-hour average")
    s["stop_atr"] = round(r.uniform(1.5, 4.0), 1)
    s["stop_max"] = round(r.uniform(0.08, 0.20), 2)
    s["trail_start_r"] = round(r.uniform(0.5, 3.0), 1)
    k = round(r.uniform(2.0, 6.0), 1)
    s["trail_atr"] = [[0.0, k], [0.10, round(k + 1, 1)], [0.25, round(k + 2, 1)]]
    s["time_stop_hours"] = r.choice([6, 8, 12, 24, 48, 72])
    s["time_stop_min_gain"] = round(r.uniform(0.0, 0.04), 3)
    if fam == "trend_daily":                   # keep its own multi-day exits (panel 2026-12-09: they were overwritten
        s.update(td)                           # above, so random daily-trend ideas never held for days)
        k = td["trail_atr"][0][1]
    if fam == "flush_bounce":                  # its own exits: wide stop, fixed target, held for days
        s.update(fb)
    if fam == "us_close_fade":                 # its own exits: stop 1.5x the hour's move (1.5-4%), sell at 1R or after 4 h
        s.update(stop_move_x=1.5, stop_min=0.015, stop_max=0.04, take_profit_r=1.0, trail_start_r=99,
                 time_stop_hours=4, time_stop_min_gain=1.0)
    if r.random() < 0.4:                       # buy with a limit order: lower fee, no spread, but may not fill
        s["entry_order"] = "limit"
        s["limit_offset"] = r.choice([0.0, 0.0, 0.0025, 0.005, 0.01])
        s["limit_wait_min"] = r.choice([5, 15, 30, 60, 120])
        title += ", limit buys"
        words.append(f"buys with a limit order {s['limit_offset'] * 100:.2g}% under the bid, waiting up to {s['limit_wait_min']} min")
    if r.random() < 0.5:                       # bet size and how many at once
        s["position_pct"] = round(r.uniform(0.25, 0.6), 2)
        s["max_positions"] = r.choice([1, 2, 3])
        if s["max_positions"] * s["position_pct"] > 1:
            s["position_pct"] = round(1 / s["max_positions"], 2)
        words.append(f"bets {s['position_pct'] * 100:.0f}% a trade, up to {s['max_positions']} at once")
    if fam == "us_close_fade":
        words.append("stop 1.5x the hour's move (1.5-4%), sells at 1x the risk or after 4 hours")
    elif fam == "flush_bounce":
        words.append(f"stop {s['stop_atr']} ATR (max {s['stop_max'] * 100:.0f}%), sells at {s['take_profit_r']}x the risk "
                     f"or after {s['time_stop_hours']}h")
    else:
        words.append(f"stop {s['stop_atr']} ATR (max {s['stop_max'] * 100:.0f}%), trails from {s['trail_start_r']}x risk at "
                     f"{k} ATR, gives up after {s['time_stop_hours']}h under +{s['time_stop_min_gain'] * 100:.1f}%")
    return {"id": sid, "name": f"{title} · {every}m", "family": fam, "check_every": every, "set": s,
            "about": "; ".join(words) + ".", "origin": "search", "added": today, "status": "candidate"}


def _rounded(v):
    if isinstance(v, float):
        return float(f"{v:.3g}")
    if isinstance(v, (list, tuple)):
        return [_rounded(x) for x in v]
    if isinstance(v, dict):
        return {k: _rounded(x) for k, x in v.items()}
    return v


def fingerprint(s):
    """Two strategies with the same entry idea, timing and settings are the same strategy, whatever their names.
    Numbers count to 3 significant digits: the big-move study's thresholds shift a hair when one more day of prices
    comes in, and that's still the same strategy."""
    return json.dumps([s.get("family"), s.get("check_every"), _rounded(s.get("set", {}))], sort_keys=True)


def make_candidates(today, taken, n=NEW_PER_DAY, known=()):
    """Today's new ideas. The same date always gives the same ideas with the same ids, and ids already used or exact
    copies of known strategies are skipped, so a second run on the same day never re-adds a strategy under a new name."""
    r = random.Random(f"lab-{today}")
    seen, out = set(known), []
    for i in range(1, n + 1):
        sid = f"S{today[5:7]}{today[8:10]}{i:02d}"
        c = random_strategy(r, sid, today)          # always drawn, so the ids keep matching the same ideas
        if sid in taken or fingerprint(c) in seen:
            continue
        seen.add(fingerprint(c))
        out.append(c)
    return out


LEARN_MIN_EXITS = 15
EXIT_SUFFIXES = (" · looser exits", " · tighter exits")
ENTRY_SUFFIXES = (" · patient buys", " · quicker buys")


def ids_used_today(folder, today):
    """Ids an earlier run today already tested (kept in lab/backtest/results.json as "ids_today"). A new idea must
    not take one of them: otherwise the same id in the results table means a different rule from run to run
    (Grok's lab audit, 2026-12-11: 28 ids changed rules in a day)."""
    try:
        got = json.loads((folder / "results.json").read_text()).get("ids_today") or {}
    except (OSError, ValueError, AttributeError):
        return set()
    return set(got.get("ids") or []) if got.get("date") == today else set()


def _new_id(prefix, today, taken, start=1):
    n = start
    while f"{prefix}{today[5:7]}{today[8:10]}{n:02d}" in taken:
        n += 1
    return f"{prefix}{today[5:7]}{today[8:10]}{n:02d}"


def learned_entries(active, past, base_p, today, taken, top=3):
    """Learn from buy timing. Mostly bought late / a cheaper price came soon after -> a version that waits for a
    better price with a limit order (or waits longer and deeper if it already does). Mostly good timing on a
    limit-order strategy -> a version that buys straight away."""
    ranked = sorted((s for s in active if (past.get(s["id"], {}).get("entries") or {}).get("judged", 0) >= LEARN_MIN_EXITS),
                    key=lambda s: -past[s["id"]]["return_pct"])
    out, taken = [], set(taken)
    for s in ranked[:top]:
        en, p = past[s["id"]]["entries"], params_for(s, base_p)
        early = en["late_pct"] + en["wait_pct"]
        new = dict(s.get("set", {}))
        if early >= 50 and early > en["good_pct"]:
            mode = "patient"
            if p.get("entry_order") == "limit":
                new["limit_offset"] = round(min(0.02, p.get("limit_offset", 0.0) + 0.005), 4)
                new["limit_wait_min"] = int(min(240, p.get("limit_wait_min", 15) * 2))
            else:
                new.update(entry_order="limit", limit_offset=0.01 if en["late_pct"] > en["wait_pct"] else 0.005,
                           limit_wait_min=60)
            how = (f"waits for a price {new['limit_offset'] * 100:.1f}% lower (up to {new['limit_wait_min']} min) "
                   f"because {early:.0f}% of its buys dipped first")
        elif en["good_pct"] >= 55 and p.get("entry_order") == "limit":
            mode = "quicker"
            for k in ("entry_order", "limit_offset", "limit_wait_min"):
                new.pop(k, None)
            how = f"buys straight away because {en['good_pct']:.0f}% of its buys rose first"
        else:
            continue
        sid = _new_id("E", today, taken)
        taken.add(sid)
        name = s["name"]
        for suf in ENTRY_SUFFIXES:
            name = name.replace(suf, "")
        out.append({"id": sid, "name": f"{name} · {mode} buys", "family": s["family"], "check_every": s["check_every"],
                    "set": new, "origin": "learned", "parent": s["id"], "added": today, "status": "candidate",
                    "about": f"Same signals as {s['id']}, but {how} in the 90-day test."})
    return out


def learned_exits(active, past, base_p, today, taken, top=3):
    """Learn from how the best strategies' sales turned out over the next 24 hours. Mostly sold too early -> a
    version that gives trades more room. Mostly good exits -> a version that takes profit sooner. The new versions
    then compete like any new idea."""
    ranked = sorted((s for s in active if (past.get(s["id"], {}).get("exits") or {}).get("judged", 0) >= LEARN_MIN_EXITS),
                    key=lambda s: -past[s["id"]]["return_pct"])
    out, n = [], 1
    for s in ranked[:top]:
        ex, p = past[s["id"]]["exits"], params_for(s, base_p)
        if ex["too_early_pct"] >= 35 and ex["too_early_pct"] > ex["good_pct"]:
            mode = "looser"
            new = {"trail_atr": [[th, round(m + 1, 1)] for th, m in p["trail_atr"]],
                   "trail_start_r": round(min(3.0, p["trail_start_r"] + 0.5), 1),
                   "stop_atr": round(min(4.0, p["stop_atr"] + 0.5), 1),
                   "time_stop_hours": min(72, int(p["time_stop_hours"] * 2))}
            how = "gives trades more room: wider trailing stop, trails later, longer before giving up"
        elif ex["good_pct"] >= 50:
            mode = "tighter"
            new = {"trail_atr": [[th, round(max(1.5, m - 1), 1)] for th, m in p["trail_atr"]],
                   "trail_start_r": round(max(0.5, p["trail_start_r"] - 0.5), 1),
                   "time_stop_hours": max(6, int(p["time_stop_hours"] // 2))}
            how = "takes profit sooner: closer trailing stop that starts earlier, gives up sooner"
        else:
            continue
        while True:
            sid = f"T{today[5:7]}{today[8:10]}{n:02d}"
            n += 1
            if sid not in taken:
                break
        name = s["name"]
        for suf in EXIT_SUFFIXES:
            name = name.replace(suf, "")
        early = ex.get("avg_missed_when_early_pct")
        out.append({"id": sid, "name": f"{name} · {mode} exits", "family": s["family"], "check_every": s["check_every"],
                    "set": {**s.get("set", {}), **new}, "origin": "learned", "parent": s["id"], "added": today,
                    "status": "candidate",
                    "about": f"Same buys as {s['id']}. After its sales in the 90-day test, {ex['too_early_pct']}% were too early"
                             + (f" (missing {early}% on those)" if early else "") + f" and {ex['good_pct']}% were good exits, "
                             f"so this version {how}."})
    return out


SWEEP_KEYS = {"breakout": ["breakout_lookback", "vol_mult"], "vol_spike": ["spike_pct", "spike_vol"],
              "momentum": ["mom_bars", "mom_pct", "mom_vol"], "drop_bounce": ["drop_bars", "drop_pct", "bounce_vol"],
              "rsi_dip": ["rsi_max"], "strength": ["rank_min"], "crowded_fade": ["fund_max"], "fear_buy": ["fng_max"],
              "stocks_follow": ["ndx_min", "spx_min"],
              "levels": ["lvl_tol", "lvl_swing", "lvl_look"],          # where the support/resistance line is drawn
              "capitulation": ["cap_drop", "cap_vol", "cap_look"], "btc_lead": ["lead_btc", "lag_frac", "lead_bars"]}
SWEEP_PARENTS = 3
ROBUST_SHARE = 0.6           # a setting only counts if at least 60% of its neighbors also make money
SWEEP_BEAT_PARENT = 3.0      # and a changed version must beat its parent by 3+ points to be worth a slot


def sweep_neighbors(active, past, base_p, today, taken, top=SWEEP_PARENTS):
    """Brandon (2026-12-08): are we throwing away winners because of their settings? For the best strategies, try
    each entry setting a bit lower and higher (x0.75, x1.33), the stop tighter and wider (x0.75, x1.5) and the time
    limit halved and doubled. A neighbor only gets a chance to join if most of the parent's neighbors make money too:
    a setting that only works on its own is usually luck."""
    ranked = [s for s in active if s["id"] not in ("A", "Y", "Z") and (past.get(s["id"]) or {}).get("closed", 0) >= 30
              and (past[s["id"]].get("profit_factor") or 0) >= 1.1 and past[s["id"]]["return_pct"] > 0]
    ranked.sort(key=lambda s: -past[s["id"]]["return_pct"])
    out, taken = [], set(taken)
    for s in ranked[:top]:
        p = params_for(s, base_p)
        tweaks = []
        for k in SWEEP_KEYS.get(s["family"], []):
            v = p.get(k)
            if isinstance(v, (int, float)) and v:
                for f in (0.75, 1.33):
                    nv = max(1, round(v * f)) if isinstance(v, int) else round(v * f, 6)
                    if k == "rank_min":
                        nv = min(0.97, nv)
                    if nv != v:
                        tweaks.append((k, nv, f"{k} {v:g} -> {nv:g}"))
        for k, fs in (("stop_atr", (0.75, 1.5)), ("time_stop_hours", (0.5, 2.0))):
            v = p.get(k)
            if v:
                for f in fs:
                    nv = max(1, int(round(v * f))) if k == "time_stop_hours" else round(v * f, 2)
                    extra = {"stop_max": round(min(0.3, p["stop_max"] * f), 3)} if k == "stop_atr" and f > 1 else {}
                    tweaks.append((k, nv, f"{'stop' if k == 'stop_atr' else 'time limit'} x{f:g}", extra))
        for t in tweaks:
            k, nv, what = t[:3]
            extra = t[3] if len(t) > 3 else {}
            sid = _new_id("N", today, taken)
            taken.add(sid)
            out.append({"id": sid, "name": f"{s['name'].split(' · sweep:')[0]} · sweep: {what}", "family": s["family"],
                        "check_every": s["check_every"], "set": {**s.get("set", {}), k: nv, **extra},
                        "origin": "sweep", "parent": s["id"], "added": today, "status": "candidate",
                        "about": f"Settings sweep of {s['id']}: the same strategy with {what}."})
    return out


def sweep_report(sweeps, past):
    """Per swept parent: how its neighbors did, and whether the neighborhood is robust."""
    out = []
    for parent, kids in sweeps.items():
        rows = [past[k["id"]] for k in kids if k["id"] in past]
        if not rows:
            continue
        good = sum(1 for r in rows if r["return_pct"] > 0 and (r.get("profit_factor") or 0) > 1)
        out.append({"parent": parent, "parent_return": past.get(parent, {}).get("return_pct"),
                    "robust": good / len(rows) >= ROBUST_SHARE, "share_good": round(good / len(rows) * 100),
                    "neighbors": [{"id": k["id"], "change": k["name"].split(" · sweep: ")[-1],
                                   "return_pct": past[k["id"]]["return_pct"], "profit_factor": past[k["id"]].get("profit_factor"),
                                   "closed": past[k["id"]].get("closed")} for k in kids if k["id"] in past]})
    return out


FLIP_MARGIN = 0.3            # % per trade worse than random entries, before costs, on learn AND check days


def random_gross(past, h="24h"):
    """Average move after entries of the random controls (Y, Z), before costs: what no skill looks like."""
    vals = [((past.get(i) or {}).get("entry_exit") or {}).get("gross", {}).get(h, {}).get("all") for i in ("Y", "Z")]
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else 0.0


ROOM = {"max_positions": 6, "position_pct": 0.16, "cooldown_hours_after_loss": 0}


def more_room(active, past, today, taken, top=3):
    """Hidden winners (bot/lab/rawsignals.py): every signal on its own made money after costs, beat random and won
    the unseen last 30 days, but the normal run lost, so the account rules are losing, not the idea. Tries a version
    with more room: up to 6 trades at once at 16% each ($1,600: one whole contract on most coins) and no wait after
    a loss. It is judged like any version learned from these 90 days (must also win the last 30 days on its own)."""
    out = []
    hidden = sorted((s for s in active if (past.get(s["id"], {}).get("raw") or {}).get("hidden")),
                    key=lambda s: -past[s["id"]]["raw"]["net"])
    for s in hidden[:top]:
        x = past[s["id"]]["raw"]
        if all(s.get("set", {}).get(k) == v for k, v in ROOM.items()):
            continue
        sid = _new_id("MR", today, taken)   # not "R...": those ids get the market-mood check
        taken.add(sid)
        out.append({"id": sid, "name": s["name"] + " · more room", "family": s["family"], "check_every": s["check_every"],
                    "set": {**s.get("set", {}), **ROOM}, "origin": "learned", "parent": s["id"], "added": today,
                    "status": "candidate",
                    "about": f"Same signals and exits as {s['id']}, with room to take them: up to 6 trades at once at 16% each "
                             f"and no wait after a loss. In the 90-day test {s['id']} lost "
                             f"{past[s['id']].get('return_pct', 0):+.1f}% but its signals, each traded on its own, made "
                             f"{x['net']:+.2f}% a trade after costs over {x['trades']} trades ({x.get('taken_pct')}% of them "
                             f"taken), vs {x.get('random_net')}% for random signals."})
    return out


def learned_flips(active, past, today, taken, top=3):
    """Brandon (2026-12-08): reverse the losers. Only worth it when a strategy loses because it picks the wrong
    direction, not because of costs (a reversed trade pays the same costs). So: before costs, its entries must move
    against it clearly more than random entries do, on the learn days and the unseen check days. Then try the same
    signals traded the other way (buy -> short, short -> buy)."""
    base = random_gross(past)
    out, taken = [], set(taken)
    cands = []
    for s in active:
        e = (past.get(s["id"]) or {}).get("entry_exit") or {}
        g = (e.get("gross") or {}).get("24h") or {}
        if s["id"] in ("A", "Y", "Z") or s.get("set", {}).get("flip") or e.get("learn_n", 0) < 25 or e.get("check_n", 0) < 10:
            continue
        if g.get("learn") is None or g.get("check") is None:
            continue
        if g["learn"] < base - FLIP_MARGIN and g["check"] < base - FLIP_MARGIN and g["learn"] < 0 and g["check"] < 0:
            cands.append((g["learn"] + g["check"], s, g))
    for _, s, g in sorted(cands, key=lambda x: x[0])[:top]:
        sid = _new_id("F", today, taken)
        taken.add(sid)
        side = "buys" if s.get("set", {}).get("side") == "short" else "shorts"
        out.append({"id": sid, "name": f"{s['name']} · flipped", "family": s["family"], "check_every": s["check_every"],
                    "set": {**s.get("set", {}), "flip": True}, "origin": "learned", "parent": s["id"], "added": today,
                    "status": "candidate",
                    "about": f"{s['id']} reversed: {side} at the exact moments {s['id']} signals the other way. Before costs, "
                             f"{s['id']}'s entries moved {g['learn']:+.2f}% (learn days) and {g['check']:+.2f}% (unseen days) "
                             f"in its direction after 24 h, vs {base:+.2f}% for random entries: it picks the wrong side."})
    return out


DEPLOY_MIN_SHARE = 0.35       # a deploy filter must keep at least 35% of the trades


def entry_features(trades):
    """Each closed trade with the measurements at its entry: [(entry time, pnl, features)]."""
    last, out = {}, []
    for t in trades:
        if t.get("side") in ("buy", "short"):
            last[t["symbol"]] = (t["ts"], t.get("f") or {})
        elif t.get("side") in ("sell", "cover") and t.get("pnl") is not None and t["symbol"] in last:
            ts, f = last.pop(t["symbol"])
            out.append((datetime.fromisoformat(ts), t["pnl"], f))
    return out


def learned_deploy(active, past, trades, cut, today, taken, top=4):
    """Brandon (2026-12-08): a strategy that only wins in some markets should only be switched on in those. For each
    strategy with enough trades, try one condition at a time (each measurement above or below its middle value on the
    learn days) and keep the one that improves the learn days most while keeping 35%+ of the trades. A version with
    that condition joins only if it also beats the strategy on the unseen check days and makes money there."""
    from bot.lab.engine import DEPLOY_KEYS
    out, taken, cands = [], set(taken), []
    for s in active:
        if s["id"] in ("A", "Y", "Z") or s.get("set", {}).get("when"):
            continue
        rows = entry_features(trades.get(s["id"], []))
        learn = [r for r in rows if r[0] < cut]
        check = [r for r in rows if r[0] >= cut]
        if len(learn) < 30 or len(check) < 10:
            continue
        best = None
        for k in DEPLOY_KEYS:
            vals = sorted(r[2][k] for r in learn if r[2].get(k) is not None)
            if len(vals) < 20:
                continue
            mid = vals[len(vals) // 2]
            for lo, hi in ((-1e18, mid), (mid, 1e18)):
                keep = [r for r in learn if r[2].get(k) is not None and lo <= r[2][k] < hi]
                if len(keep) < DEPLOY_MIN_SHARE * len(learn):
                    continue
                gain = sum(r[1] for r in keep) - sum(r[1] for r in learn)
                if best is None or gain > best[0]:
                    best = (gain, k, lo, hi)
        if not best or best[0] <= 0:
            continue
        _, k, lo, hi = best
        kept_check = sum(r[1] for r in check if r[2].get(k) is not None and lo <= r[2][k] < hi)
        all_check = sum(r[1] for r in check)
        if kept_check > all_check and kept_check > 0:
            cands.append((kept_check - all_check, s, k, lo, hi, kept_check, all_check))
    for _, s, k, lo, hi, kc, ac in sorted(cands, key=lambda x: -x[0])[:top]:
        sid = _new_id("W", today, taken)
        taken.add(sid)
        cond = moves.describe([[k, lo, hi]])
        out.append({"id": sid, "name": f"{s['name']} · only when {cond}"[:140], "family": s["family"],
                    "check_every": s["check_every"], "set": {**s.get("set", {}), "when": [[k, lo, hi]]},
                    "origin": "learned", "parent": s["id"], "added": today, "status": "candidate",
                    "about": f"{s['id']}, switched on only when {cond}. Learned on the first 60 days; on the unseen last 30 "
                             f"days its trades in that condition made ${kc:+.2f} vs ${ac:+.2f} for all its trades."})
    return out


def menu_exits(active, past, today, taken, top=4, base_p=None):
    """Learn exits from the exit menu (bot/lab/exitlab.py): when the exit that did best on a strategy's own entries over
    the learn days also beats the strategy's own exits on the unseen check days (and makes money there), try a
    version that sells that way. Judged like every new idea before it joins."""
    from bot.lab import exitlab
    out, taken = [], set(taken)
    cands = []
    for s in active:
        e = (past.get(s["id"]) or {}).get("entry_exit") or {}
        b = e.get("best_learn")
        if not b or e.get("check_n", 0) < 15 or e.get("learn_n", 0) < 25 or s["id"] in ("A", "Y", "Z"):
            continue
        m, own = e["menu"][b], e["actual"]
        if m["check"] is None or m["check"] <= 0.05 or own["check"] is None or m["check"] <= own["check"] + 0.1:
            continue
        if own["learn"] is not None and m["learn"] <= own["learn"]:
            continue
        cands.append((m["check"] - own["check"], s, b, m, own))
    for gain, s, b, m, own in sorted(cands, key=lambda x: -x[0])[:top]:
        new = {**s.get("set", {}), **exitlab.settings_for(b, params_for(s, base_p) if base_p else None)}
        for k in ("trail_atr",):
            new.pop(k, None)
        if new == s.get("set", {}):
            continue
        sid = _new_id("X", today, taken)
        taken.add(sid)
        name = s["name"].split(" · exit: ")[0]
        for suf in EXIT_SUFFIXES:
            name = name.replace(suf, "")
        out.append({"id": sid, "name": f"{name} · exit: {b}", "family": s["family"], "check_every": s["check_every"],
                    "set": new, "origin": "learned", "parent": s["id"], "added": today, "status": "candidate",
                    "about": f"Same entries as {s['id']}, but sells by '{b}'. Replayed on {s['id']}'s own entries, that exit "
                             f"averaged {m['learn']:+.2f}% per trade on the learn days and {m['check']:+.2f}% on the unseen "
                             f"check days, vs {own['check']:+.2f}% with its own exits."})
    return out


EXITS_15R = {"day": {"take_profit_r": 1.5, "trail_start_r": 99, "time_stop_hours": 24, "time_stop_min_gain": 1.0},
             "week": {"take_profit_r": 1.5, "trail_start_r": 99, "time_stop_hours": 168, "time_stop_min_gain": 1.0,
                      "stop_atr": 8.0, "stop_min": 0.06, "stop_max": 0.25}}


def from_study(res, today, taken, known, top=3, side="long", big=False, mode=None):
    """Turn the study's confirmed early signs into new strategies to test (for shorts: signs before drops)."""
    r = random.Random(f"early-{side}-{today}")
    out, taken = [], set(taken)
    for c in res.get("confirmed", []):
        if len(out) == top:
            break
        s = {"conds": c["conds"]}
        if side == "short":
            s["side"] = "short"
        elif r.random() < 0.5:
            s.update(entry_order="limit", limit_wait_min=r.choice([15, 30, 60]))
        if mode:                      # the opportunity screen: sell at +1.5R, stop at -1R, within a day or a week
            s.update(EXITS_15R[mode])
            s.pop("entry_order", None), s.pop("limit_wait_min", None)
        elif big:                     # built for the big swing: wide stop, sell at 3x the risk or after 4 days
            s.update(stop_atr=3.5, stop_max=0.2, take_profit_r=3.0, trail_start_r=99, time_stop_hours=96, time_stop_min_gain=1.0)
        elif r.random() < 0.5:
            s.update(trail_start_r=1.0, trail_atr=[[0.0, 2.5], [0.10, 3.0], [0.25, 3.5]], time_stop_hours=6)
        every = r.choice([5, 15])
        word = "drop" if side == "short" else "jump"
        pre = {"day": ("O", "Q"), "week": ("V", "U")}.get(mode) or (("B", "K") if big else ("M", "D"))
        cand = {"id": _new_id(pre[1] if side == "short" else pre[0], today, taken),
                "family": "early_signs", "check_every": every, "set": s,
                "name": ("Short: " if side == "short" else "") + ({"day": "1.5R-in-a-day signs: ", "week": "1.5R-in-a-week signs: "}.get(mode) or ("big-swing signs: " if big else ("early signs of a drop: " if side == "short" else "Early signs: ")))
                        + f"{moves.describe(c['conds'], side == 'short')}"[:80] + f" · {every}m",
                "about": ("Short (bets on a fall), upside-down prices: " if side == "short" else "") +
                         (f"From the opportunity screen: when {moves.describe(c['conds'], side == 'short')}, a chance at +1.5R "
                          f"(1.5x the risk) {'within a day' if mode == 'day' else 'within a week'} was " if mode else
                          f"From the big-move study: when {moves.describe(c['conds'], side == 'short')}, a {res['move_pct']:.0f}%+ {word} within {moves._within(res['within_min'])} was ")
                         + f"{c['jump_lift_learn']}x as likely as normal on the learn days and {c['jump_lift_check']}x on the "
                         f"30 unseen check days."
                         + (" Buys with a limit order." if s.get("entry_order") else ""),
                "origin": "study", "added": today, "status": "candidate"}
        if fingerprint(cand) in known:
            continue
        taken.add(cand["id"])
        out.append(cand)
    return out


def learned_hours(active, past, reports, today, taken, top=5):
    """Versions of the best strategies that only trade the sessions that made money on the learn days."""
    ranked = sorted((s for s in active if past.get(s["id"], {}).get("closed", 0) >= sessions.MIN_TRADES
                     and s["id"] in reports and not (s.get("set") or {}).get("hours")),
                    key=lambda s: -past[s["id"]]["return_pct"])
    out, taken = [], set(taken)
    for s in ranked[:top]:
        hours = sessions.pick_hours(reports[s["id"]])
        if not hours:
            continue
        sid = _new_id("H", today, taken)
        taken.add(sid)
        out.append({"id": sid, "name": f"{s['name']} · {', '.join(sessions.NAMES[h].split(' (')[0] for h in hours)} only",
                    "family": s["family"], "check_every": s["check_every"], "set": {**s.get("set", {}), "hours": hours},
                    "origin": "learned", "parent": s["id"], "added": today, "status": "candidate",
                    "about": f"Same as {s['id']}, but only opens trades in {sessions.describe(hours)}: the sessions where it "
                             "made money on the first 60 of the last 90 days. Kept only if it also beat the all-day version "
                             "on the last 30 days, which that choice never saw."})
    return out


def learned_moods(active, past, trades, cut, today, taken, top=5):
    """Versions of the best strategies that only trade in the market moods (up / down / choppy) where they made
    money on the learn days. Checked on the unseen days like trading hours."""
    ranked = sorted((s for s in active if past.get(s["id"], {}).get("closed", 0) >= sessions.MIN_TRADES
                     and s["id"] in trades and not (s.get("set") or {}).get("regime")),
                    key=lambda s: -past[s["id"]]["return_pct"])
    out, taken = [], set(taken)
    for s in ranked[:top]:
        moods = sessions.pick_moods(sessions.mood_report(trades[s["id"]], cut))
        if not moods:
            continue
        sid = _new_id("R", today, taken)
        taken.add(sid)
        out.append({"id": sid, "name": f"{s['name']} · {'/'.join(moods)} market only", "family": s["family"],
                    "check_every": s["check_every"], "set": {**s.get("set", {}), "regime": moods}, "origin": "learned",
                    "parent": s["id"], "added": today, "status": "candidate",
                    "about": f"Same as {s['id']}, but only opens trades in a {' or '.join(sessions.MOOD_NAMES[m] for m in moods)} "
                             "(Bitcoin vs its 50-day average), where it made money on the first 60 of the last 90 days. "
                             "Kept only if it also beat the all-moods version on the last 30 days."})
    return out


def _pf(pf, made_money):
    """A missing profit factor means nothing lost: counts as passing if it made money."""
    return float("inf") if pf is None and made_money else (pf or 0)


def _passes(r):
    return (r["closed"] >= PROMOTE["closed"] and (r.get("profit_factor") or 0) >= PROMOTE["profit_factor"]
            and r["return_pct"] > 0 and (r.get("first_half_pct") or 0) > 0 and (r.get("second_half_pct") or 0) > 0
            and r["max_drawdown_pct"] > PROMOTE["max_drawdown_pct"])


def _check_ok(c, r):
    """Derived versions only: they must also make money on the unseen last 30 days (r["check"], from the backtest)."""
    if c.get("origin") not in DERIVED:
        return True
    k = r.get("check") or {}
    return (k.get("n", 0) >= CHECK_MIN_TRADES and k.get("pnl", 0) > 0
            and _pf(k.get("pf"), k.get("pnl", 0) > 0) >= CHECK_MIN_PF)


def _explore_ok(r, a_past):
    return (r["closed"] >= EXPLORE_MIN_TRADES and r["return_pct"] >= a_past + EXPLORE_BEAT_A and r["return_pct"] > 0
            and _pf(r.get("profit_factor"), r["return_pct"] > 0) >= EXPLORE_MIN_PF)


def autopsy(r, past):
    """One line on why a strategy loses, from its 90-day results: direction before costs vs random entries, entry
    timing vs random, and whether another exit on the same entries would have done better (bot/lab/exitlab.py)."""
    e = (r or {}).get("entry_exit") or {}
    if not e.get("entries"):
        return ""
    words = []
    g = ((e.get("gross") or {}).get("24h") or {}).get("all")
    base = random_gross(past)
    if g is not None:
        if g < base - FLIP_MARGIN:
            words.append(f"picks the wrong side ({g:+.2f}% its way after 24 h before costs, random {base:+.2f}%)")
        elif g > base + FLIP_MARGIN:
            words.append(f"picks the right side ({g:+.2f}% vs random {base:+.2f}%) but its exits or costs give it back")
        else:
            words.append(f"no edge before costs ({g:+.2f}% vs random {base:+.2f}%): costs decide")
    ups = [((past.get(i) or {}).get("entry_exit") or {}).get("up_first_pct") for i in ("Y", "Z")]
    ups = [u for u in ups if u is not None]
    if e.get("up_first_pct") is not None and ups:
        words.append(f"entries went its way first {e['up_first_pct']:.0f}% of the time (random {sum(ups) / len(ups):.0f}%)")
    b = e.get("best_learn")
    own = (e.get("actual") or {}).get("check")
    if b and own is not None and (e["menu"].get(b) or {}).get("check") is not None and e["menu"][b]["check"] > own + 0.1:
        words.append(f"exit '{b}' would have done {e['menu'][b]['check']:+.2f}% a trade vs {own:+.2f}% on unseen days")
    return "; ".join(words)


def rescued_from_longcheck(doc, today, taken):
    """Strategies the 2-year check rescued (a fix chosen on its first 6-month period that also held up on the later
    unseen ones), and chart sizes that held up with a real entry edge: they join the lab as new strategies."""
    try:
        got = json.loads((ROOT / "lab" / "longcheck" / "rescued.json").read_text())
    except (OSError, ValueError):
        return []
    known = {fingerprint(s) for s in doc["strategies"]}
    out = []
    for s in got:
        if fingerprint(s) in known:
            continue
        sid = _new_id("RS", today, taken)
        taken.add(sid)
        out.append({"id": sid, "name": s["name"], "family": s["family"], "check_every": s["check_every"], "set": s["set"],
                    "origin": "rescue", "parent": s.get("parent"), "added": today, "status": "active",
                    "about": f"Rescued by the 2-year check: {s.get('parent')} with one fix ({s.get('fix')}), " + (
                        "which held up over the 2 years and whose entry beat random entries with the same exit."
                        if str(s.get("fix", "")).endswith("chart") else
                        "picked on its first 6 months of prices, that also made money in the later periods it wasn't "
                        "picked on (outside the 90-day test).")})
        if s.get("chosen_on"):            # picked on past data: only the years outside that window judge it (G1)
            out[-1]["chosen_on"] = s["chosen_on"]
    return out


# the contest rules and the random-entry controls: never retired (SR = random shorts and L7 = random limit buys added
# 2026-12-10, after L7 was retired "to make room": a control that can be retired is no yardstick)
CONTROLS = ("A", "Y", "Z", "SR", "L7")


LIVE_ONLY_GRACE_DAYS = 14   # panel G8 (2026-12-11): live-only strategies get this long before they can be retired to make room
LIVE_ONLY_PROTECTED = 4      # at most this many at a time (the youngest)


def live_only(s):
    """No 90-day test can judge it (follows live trader feeds, or looks every minute): only live trades can."""
    return s.get("family") == "smart_money" or s.get("check_every") not in (5, 15)


def protected(strategies, today):
    """Ids of live-only strategies still in their grace period (the LIVE_ONLY_PROTECTED youngest)."""
    now = datetime.fromisoformat(today)
    young = [s for s in strategies if s.get("status", "active") == "active" and live_only(s)
             and (now - datetime.fromisoformat(s.get("added", today))).days < LIVE_ONLY_GRACE_DAYS]
    young.sort(key=lambda s: (s.get("added", today), s["id"]), reverse=True)
    return {s["id"] for s in young[:LIVE_ONLY_PROTECTED]}


def base_id(i):
    """The strategy a chart, exit, rescue or H48 version came from: "G5@4h" -> "G5", "W120903@1h~market" -> "W120903"."""
    return (i or "").split("@")[0].split("~")[0]


def finalists(prev):
    """Panel 2026-12-12 (B1): base ids the latest 2-year check (lab/longcheck/results.json, `prev`) found holding up
    (any chart size), rescued, or with a real entry edge, whatever their status today (longcheck.kept_from's rule).
    They can't be retired to make room: on 2026-12-12 the daily job retired G5 and W120903, both 2-year finalists, for
    idea-pipeline joins picked on the 90 days."""
    from bot.lab.longcheck import kept_from          # imported late: longcheck imports this module
    return set(kept_from(prev or {}))


def kept_versions_of(strategies):
    """Base ids of active chart (@), exit/rescue (~) and rescue (RS) versions' parents, plus strategies asked for by name
    in the deep check ("deep_check": true): retiring them would cut the line the version is judged against."""
    act = [s for s in strategies if s.get("status", "active") == "active"]
    out = {base_id(s.get("parent")) for s in act if s.get("parent") and (
        s.get("origin") == "rescue" or s["id"].startswith("RS") or "@" in s["id"] or "~" in s["id"])}
    out |= {base_id(s["id"]) for s in act if "@" in s["id"] or "~" in s["id"]}
    out |= {s["id"] for s in act if s.get("deep_check")}
    return out - {""}


def weakest(strategies, live_by, past, today, keep=()):
    """The active strategy to retire when the lab is full: 3+ days old, never a control, judged on its live return
    once it has RETIRE_MIN_TRADES+ live trades, else on its 90-day test (Claude review 2026-12-09: the live lab restarts
    from scratch at times, and a few hours of live noise used to decide, which could even retire a random control).
    keep: base ids that stay (finalists(), panel 2026-12-12); parents of active chart/rescue versions stay too.
    None left to retire: None (the newcomer waits)."""
    now = datetime.fromisoformat(today)

    def score(s):
        L = live_by.get(s["id"]) or {}
        if (L.get("closed") or 0) >= RETIRE_MIN_TRADES:
            return L.get("return_pct", 0)
        return (past.get(s["id"]) or {}).get("return_pct", 0)
    safe = protected(strategies, today) | set(keep) | kept_versions_of(strategies)
    pool = [s for s in strategies if s.get("status", "active") == "active" and s["id"] not in CONTROLS
            and s["id"] not in safe and (now - datetime.fromisoformat(s.get("added", today))).days >= 3]
    return min(pool, key=score) if pool else None


RESCUE_ROOM = "made room for a strategy the 2-year check rescued"


def add_rescued(doc, rescued, past, live, today, why=RESCUE_ROOM, keep=()):
    """Adds the 2-year check's rescues to doc (in place). A rescue passed the hardest test we have (2 years, fix
    chosen on its first period, held up on the later ones), so when the lab is full it retires the weakest strategy to
    get in (Claude review 2026-12-09: two rescues sat outside the full lab). why: the retirement reason (the caller says
    who the room is for); keep: see weakest(). Returns the change log lines."""
    live_by = {r["id"]: r for r in (live or {}).get("results", [])}
    changes = []
    for s in rescued:
        if sum(1 for x in doc["strategies"] if x.get("status", "active") == "active") >= MAX_ACTIVE:
            worst = weakest(doc["strategies"], live_by, past, today, keep)
            if not worst:
                continue
            worst.update(status="retired", retired_at=today, reason=why)
            changes.append({"at": today, "action": "retired", "id": worst["id"], "name": worst["name"], "reason": why,
                            "by": "daily lab job"})
        doc["strategies"].append(s)
        changes.append({"at": today, "action": "added", "id": s["id"], "name": s["name"], "reason": s["about"],
                        "by": "daily lab job (2-year rescue)"})
    return changes


PIPELINE_ROOM = "made room for an idea-pipeline fix that passed the 90-day quick test"


def review_ideas(pipe, doc, cands, past, live, today, keep=(), trades=None):
    """The idea pipeline (bot/lab/pipeline.py): record today's fixes, let the ones that passed the quick test join the
    lab (marked for the 2-year check), and send today's failures into review: every strategy retired today, then the
    near misses among today's new ideas (picked the right side before costs but lost).
    At most one join per idea (root) a day, the best 90-day one (panel 2026-12-12: 4 of the day's 8 joins were fixes
    of MD1, each retiring a strategy to make room)."""
    from bot.lab import pipeline
    rand = random_gross(past)
    by_id = {c["id"]: c for c in cands}
    passed = pipeline.update(pipe, past, rand, today, trades)
    passed.sort(key=lambda x: -((past.get(x[1]) or {}).get("return_pct") or -999))
    roots = {x.get("parent") for x in doc["strategies"] if x.get("origin") == "review" and x.get("added") == today}
    join = []
    for root, fid in passed:
        c = by_id.get(fid)
        if root in roots:
            continue
        if c and not any(x["id"] == fid for x in doc["strategies"]):
            roots.add(root)
            r = past[fid]
            c = {**c, "status": "active", "long_check": True, "parent": root,
                 "past_test": {k: r.get(k) for k in ("return_pct", "closed", "win_rate", "profit_factor", "max_drawdown_pct")},
                 "about": f"Passed the quick test after review ({r['return_pct']:+.1f}% in 90 days, {r['closed']} trades, "
                          f"profit factor {r.get('profit_factor')}); next: the 2-year check. " + c.get("about", "")}
            join.append(c)
    changes = add_rescued(doc, join, past, live, today, PIPELINE_ROOM, keep)
    for c in changes:
        if c["action"] == "added":
            c["by"] = "daily lab job (idea pipeline)"
    n = 0
    for s in doc["strategies"]:                     # retired today, by anyone
        if s.get("status") == "retired" and s.get("retired_at") == today and n < pipeline.MAX_NEW_PER_DAY:
            n += pipeline.enter(pipe, s, past.get(s["id"]), rand, today, f"retired: {s.get('reason', '')[:200]}")
    near = [c for c in cands if c.get("origin") != "review" and c["id"] in past
            and not any(x["id"] == c["id"] for x in doc["strategies"])
            and pipeline.diagnose(past[c["id"]], rand) == "exits or costs" and (past[c["id"]].get("closed") or 0) >= 15]
    near.sort(key=lambda c: -(pipeline.gross(past[c["id"]]) or 0))
    for c in near:
        if n >= pipeline.MAX_NEW_PER_DAY:
            break
        n += pipeline.enter(pipe, c, past[c["id"]], rand, today, "new idea that picked the right side but lost")
    return changes


def decide(doc, past, live, today, finals=()):
    """doc: lab/strategies.json; past: {id: 90-day result}; live: lab/live-summary.json or None; finals: finalists()
    (never retired to make room). Returns (new doc, list of changes)."""
    strategies = [dict(s) for s in doc.get("strategies", []) if s.get("status") != "candidate"]
    act = [s for s in strategies if s.get("status", "active") == "active"]
    live_by = {r["id"]: r for r in (live or {}).get("results", [])}
    changes, now = [], datetime.fromisoformat(today)
    a_past = past.get(YARDSTICK, {}).get("return_pct")
    a_live = live_by.get(YARDSTICK, {}).get("return_pct")

    def retire(s, why):
        d = autopsy(past.get(s["id"]), past)          # Brandon: before giving up on a strategy, say why it failed
        if d:
            why = f"{why}. Why: {d}"
        s["status"], s["retired_at"], s["reason"] = "retired", today, why
        changes.append({"at": today, "action": "retired", "id": s["id"], "name": s["name"], "reason": why, "by": "daily lab job"})

    # retire clear losers
    for s in act:
        if s["id"] in CONTROLS:
            continue
        L, P = live_by.get(s["id"]), past.get(s["id"])
        age = (now - datetime.fromisoformat(s.get("added", today))).days
        if L and L["return_pct"] <= RETIRE_BIG_LOSS:
            retire(s, f"lost {L['return_pct']:.0f}% live")
        elif (L and age >= RETIRE_MIN_DAYS and L["closed"] >= RETIRE_MIN_TRADES and a_live is not None
              and L["return_pct"] < a_live - RETIRE_BEHIND_A and (P is None or (P.get("profit_factor") or 0) < 1)):
            tail = "and losing in the 90-day test" if P else "and no past test"
            retire(s, f"live {L['return_pct']:+.1f}% vs contest rules {a_live:+.1f}% over {L['closed']} trades, {tail}")

    # add new winners
    act = [s for s in strategies if s.get("status", "active") == "active"]
    cands = sorted((c for c in doc.get("_candidates", []) if c["id"] in past and _check_ok(c, past[c["id"]])),
                   key=lambda c: -past[c["id"]]["return_pct"])
    strong = [c for c in cands if _passes(past[c["id"]])][:3]
    picks = [(c, "made money in both halves of the 90-day test") for c in strong]
    if not picks and a_past is not None:
        for c in cands:
            r = past[c["id"]]
            if _explore_ok(r, a_past):
                picks.append((c, f"one of today's best new ideas: made money and beat the contest rules by "
                                 f"{r['return_pct'] - a_past:.1f} points in the 90-day test; live trial"))
            if len(picks) == EXPLORE_PER_DAY:
                break
    for c, why in picks:
        if len([s for s in strategies if s.get("status", "active") == "active"]) >= MAX_ACTIVE:
            worst = weakest(strategies, live_by, past, today, finals)
            if not worst:
                break
            retire(worst, "made room for a stronger new strategy")
        r = past[c["id"]]
        c = {**c, "status": "active", "past_test": {k: r.get(k) for k in ("return_pct", "closed", "win_rate", "profit_factor", "max_drawdown_pct")}}
        strategies.append(c)
        k = r.get("check") or {}
        tail = (f"; last 30 days on its own: ${k['pnl']:+.2f} over {k['n']} trades, profit factor {k.get('pf')}"
                if c.get("origin") in DERIVED and k else "")
        changes.append({"at": today, "action": "added", "id": c["id"], "name": c["name"],
                        "reason": f"{why} ({r['return_pct']:+.1f}%, {r['closed']} trades, profit factor {r.get('profit_factor')}{tail})",
                        "by": "daily lab job"})

    retired = [s for s in strategies if s.get("status") == "retired"]
    keep = [s for s in strategies if s.get("status") != "retired"] + retired[-RETIRED_KEPT:]
    new = {k: v for k, v in doc.items() if k not in ("strategies", "_candidates")}
    new["strategies"] = keep
    return new, changes


def main():
    lab = ROOT / "lab"
    doc = json.loads((lab / "strategies.json").read_text())
    today = datetime.now(timezone.utc).date().isoformat()
    used_earlier = ids_used_today(lab / "backtest", today)
    taken = {s["id"] for s in doc["strategies"]} | used_earlier     # never reuse an id tested earlier today
    known = {fingerprint(s) for s in doc["strategies"]}
    cands = make_candidates(today, taken, known=known)
    act = [s for s in doc["strategies"] if s.get("status", "active") == "active"]
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
    from bot.lab import venue                     # Coinbase US futures: which coins, what it costs (bot/lab/venue.py)
    got = venue.refresh()
    print(f"Coinbase futures: {len(got) or 'fetch failed, using saved/built-in list of ' + str(len(venue.contracts()))} contracts", flush=True)
    symbols = venue.lab_symbols(json.loads((ROOT / "state" / "universe.json").read_text())["symbols"])
    end = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    end -= timedelta(minutes=end.minute % 5)
    md = market_data()
    from bot.lab import cache                     # saved history: only the newest candles are downloaded
    bars5 = cache.bars(md, symbols, end - timedelta(days=DAYS + WARMUP_DAYS), end, "5Min", fetch_history, 5)
    timeline = None
    try:                              # market context: funding, Fear & Greed, daily candles (bot/lab/context.py)
        from bot.lab import context
        timeline = context.build(symbols, md, log=lambda m: print(m, flush=True))
        (lab / "context").mkdir(exist_ok=True)
        (lab / "context" / "latest.json").write_text(json.dumps(context.snapshot(timeline, symbols, end), default=str, indent=1))
    except Exception as e:            # noqa: BLE001 - the lab runs without it
        print(f"market context failed: {e}", flush=True)
    try:                              # top traders on Hyperliquid: who to follow, and what their trades did
        from bot.lab import smart
        smart.run(lab, bars5, log=lambda m: print(m, flush=True))
    except Exception as e:            # noqa: BLE001 - never stops the daily job
        print(f"top-trader study failed: {e}", flush=True)
    try:                              # what shows up before big moves; confirmed signs become new strategies
        b15 = {s: [{k: v for k, v in b.items() if k != "_end"} for b in aggregate(v, 15)][:-1] for s, v in bars5.items()}
        res = moves.study(b15, timeline=timeline)
        moves.write_report(res, lab / "moves")
        study_cands = from_study(res, today, taken | {c["id"] for c in cands}, known)
        from bot.lab.shorts import flip_bars                  # the same study upside down: what comes before drops
        res_down = moves.study({s: flip_bars(v) for s, v in b15.items()}, timeline=moves.Flipped(timeline) if timeline else None)
        moves.write_report(res_down, lab / "moves" / "drops", title="What comes before big drops",
                           move_word=("drop", "jump"), flipped=True)
        study_cands += from_study(res_down, today, taken | {c["id"] for c in cands + study_cands}, known, side="short")
        res_big = moves.study(b15, timeline=timeline, move=0.10, ahead=96, every=4)       # the big swings: 10%+ in a day
        moves.write_report(res_big, lab / "moves" / "big", title="What comes before big swings (10%+ within a day)")
        res_big_down = moves.study({s: flip_bars(v) for s, v in b15.items()}, timeline=moves.Flipped(timeline) if timeline else None,
                                   move=0.10, ahead=96, every=4)
        moves.write_report(res_big_down, lab / "moves" / "big-drops", title="What comes before big falls (10%+ within a day)",
                           move_word=("drop", "jump"), flipped=True)
        big = from_study(res_big, today, taken | {c["id"] for c in cands + study_cands}, known, top=2, big=True)
        big += from_study(res_big_down, today, taken | {c["id"] for c in cands + study_cands + big}, known, top=2, side="short", big=True)
        study_cands += big
        try:                          # the opportunity screen (bot/lab/screen.py): 1.5R chances by day and by week
            from bot.lab import screen
            rows = moves.samples_r(b15, timeline)
            rows_s = moves.samples_r({s: flip_bars(v) for s, v in b15.items()}, moves.Flipped(timeline) if timeline else None)
            res_d = moves.study_rows(rows, move=0.0, ahead=96)
            res_ds = moves.study_rows(rows_s, move=0.0, ahead=96)
            wrows = screen.weekly_rows(b15, timeline)
            wrows_s = screen.weekly_rows({s: flip_bars(v) for s, v in b15.items()}, moves.Flipped(timeline) if timeline else None)
            res_w = moves.study_rows(wrows, move=0.0, ahead=96 * 7, keys=moves.CTX_FEATURES, min_learn=150, min_check=40)
            res_ws = moves.study_rows(wrows_s, move=0.0, ahead=96 * 7, keys=moves.CTX_FEATURES, min_learn=150, min_check=40)
            screen.write(lab / "screen", screen.daily(rows), screen.weekly(wrows), screen.hours(rows), res_d, res_ds, res_w, res_ws)
            taken_now = taken | {c["id"] for c in cands + study_cands}
            opp = from_study(res_d, today, taken_now, known, top=2, mode="day")
            opp += from_study(res_ds, today, taken_now | {c["id"] for c in opp}, known, top=2, side="short", mode="day")
            opp += from_study(res_w, today, taken_now | {c["id"] for c in opp}, known, top=2, mode="week")
            opp += from_study(res_ws, today, taken_now | {c["id"] for c in opp}, known, top=2, side="short", mode="week")
            study_cands += opp
            print(f"opportunity screen: {len(rows)} moments, {len(wrows)} coin-days, {len(opp)} new strategies", flush=True)
        except Exception as e:        # noqa: BLE001 - never stops the daily job
            print(f"opportunity screen failed: {e}", flush=True)
        cands += study_cands
        print(f"big-move study: {len(res.get('confirmed', []))} confirmed signs, {len(study_cands)} new strategies", flush=True)
    except Exception as e:            # noqa: BLE001 - the study must never stop the daily job
        print(f"big-move study failed: {e}", flush=True)
    from bot.lab import pipeline                  # failed ideas get reviewed and retested (Brandon, 2026-12-10)
    pipe_dir = lab / "pipeline"
    pipe = pipeline.load(pipe_dir)
    sugg = pipeline.suggestions(pipe_dir)
    pipeline.reopen(pipe, sugg, today)
    fixes = pipeline.queue(pipe, today, taken | {c["id"] for c in cands}, sugg, set(known), fingerprint,
                           active={s["id"] for s in act})
    cands += fixes
    print(f"idea pipeline: {len(fixes)} fixes to test", flush=True)
    print(f"testing {len(act)} active + {len(cands)} new strategies on {DAYS} days of {len(symbols)} coins", flush=True)
    states = None
    try:                                           # the market's state each day needs 200+ days of Bitcoin
        from bot.lab import regime
        btc_long = cache.bars(md, ["BTC/USD"], end - timedelta(days=DAYS + WARMUP_DAYS + 220), end, "15Min",
                              lambda d, s_, a0, e, tf: fetch_history(d, s_, a0, e, timeframe=tf), 15).get("BTC/USD")
        states = regime.daily(btc_long or [])
    except Exception as e:                         # noqa: BLE001 - specialists just sit out without it
        print(f"market states failed: {e}", flush=True)
    out = run_parallel(bars5, base_p, act + cands, progress=lambda t: print("  at", iso(t), flush=True),
                       timeline=timeline, raw=True, states=states)
    past = {r["id"]: r for r in out["results"]}
    cut = datetime.fromisoformat(out["from"].replace("Z", "+00:00")) + timedelta(days=DAYS * 2 / 3)
    reports = {vid: sessions.report(t, cut) for vid, t in out["trades"].items()}
    used = taken | {c["id"] for c in cands}
    learned = [x for x in learned_exits(act, past, base_p, today, used) + learned_entries(act, past, base_p, today, used)
               + menu_exits(act, past, today, used, base_p=base_p)
               + learned_hours(act, past, reports, today, used)
               + learned_moods(act, past, out["trades"], cut, today, used)
               + sweep_neighbors(act, past, base_p, today, used)
               + learned_flips(act, past, today, used)
               + learned_deploy(act, past, out["trades"], cut, today, used)
               + more_room(act, past, today, used)
               if fingerprint(x) not in known]
    if learned:                       # versions of the best strategies with exits adjusted from their own results
        print(f"testing {len(learned)} learned-exit versions", flush=True)
        extra = run_parallel(bars5, base_p, learned, timeline=timeline, raw=True)
        out["results"] += extra["results"]
        rawsignals.mark(out["results"])                       # learned versions vs the random control too
        out["trades"].update(extra["trades"])
        past.update({r["id"]: r for r in extra["results"]})
        hour_tests = []
        for x in [x for x in learned if x["id"].startswith("H")]:     # the honest check for trading hours
            mine = sessions.check_pnl(out["trades"].get(x["id"], []), cut)
            parent = sessions.check_pnl(out["trades"].get(x["parent"], []), cut)
            kept = mine > parent
            hour_tests.append({"id": x["id"], "parent": x["parent"], "hours": x["set"]["hours"], "check_pnl": mine,
                               "parent_check_pnl": parent, "kept": kept})
            if not kept:
                learned.remove(x)
        for x in [x for x in learned if x["id"].startswith("R")]:     # same check for market moods
            mine = sessions.mood_check_pnl(out["trades"].get(x["id"], []), cut)
            parent = sessions.mood_check_pnl(out["trades"].get(x["parent"], []), cut)
            kept = mine > parent
            hour_tests.append({"id": x["id"], "parent": x["parent"], "hours": [], "moods": x["set"]["regime"],
                               "check_pnl": mine, "parent_check_pnl": parent, "kept": kept})
            if not kept:
                learned.remove(x)
        out["hour_tests"] = hour_tests
        kids = {}
        for x in learned:
            if x.get("origin") == "sweep":
                kids.setdefault(x["parent"], []).append(x)
        out["sweeps"] = sweep_report(kids, past)
        shaky = {s["parent"] for s in out["sweeps"] if not s["robust"]}
        learned = [x for x in learned if x.get("origin") != "sweep" or (
            x["parent"] not in shaky and x["id"] in past
            and past[x["id"]]["return_pct"] >= past.get(x["parent"], {}).get("return_pct", 0) + SWEEP_BEAT_PARENT)]
        cands += learned
    try:
        live = json.loads((lab / "live-summary.json").read_text())
    except (OSError, ValueError):
        live = None
    try:                              # the 2-year check's finalists are never retired to make room (panel 2026-12-12)
        keep = finalists(json.loads((lab / "longcheck" / "results.json").read_text()))
    except (OSError, ValueError):
        keep = set()
    new_doc, changes = decide({**doc, "_candidates": [c for c in cands if c.get("origin") != "review"]}, past, live, today,
                              keep)
    changes += add_rescued(new_doc, rescued_from_longcheck(new_doc, today, {x["id"] for x in new_doc["strategies"]}),
                           past, live, today, keep=keep)
    changes += review_ideas(pipe, new_doc, cands, past, live, today, keep, trades=out["trades"])
    pipeline.write(pipe, pipe_dir)

    # report: active strategies plus the 10 best new ideas; trades only for active ones
    active_ids = {s["id"] for s in new_doc["strategies"] if s.get("status", "active") == "active"}
    cand_ids = {c["id"] for c in cands}
    out["ids_today"] = {"date": today, "ids": sorted(used_earlier | {r["id"] for r in out["results"]} | cand_ids)}
    for r in out["results"]:
        r["status"] = "active" if r["id"] in active_ids else "new idea (not added)" if r["id"] in cand_ids else "retired"
    top_new = [r for r in out["results"] if r["status"] == "new idea (not added)"][:10]
    out["results"] = [r for r in out["results"] if r["status"] != "new idea (not added)"] + top_new
    out["results"].sort(key=lambda r: -r["value"])
    out["sessions"] = {k: sessions.report(v, cut) for k, v in out["trades"].items() if k in active_ids}
    out["sessions_cut"] = cut.isoformat()
    out["trades"] = {k: v for k, v in out["trades"].items() if k in active_ids}
    out["tested_new"] = len(cands)
    write_report(out, lab / "backtest")

    (lab / "strategies.json").write_text(json.dumps(new_doc, indent=1))
    from bot.lab.merge import diff               # for the save step: re-applied on top of the newest files
    (lab / "backtest" / "pending.json").write_text(json.dumps(diff(doc["strategies"], new_doc["strategies"], changes), indent=1))
    try:
        log = json.loads((lab / "changes.json").read_text())
    except (OSError, ValueError):
        log = []
    (lab / "changes.json").write_text(json.dumps((log + changes)[-500:], indent=1))
    print(f"done: {len(changes)} changes", flush=True)
    for c in changes:
        print(f"  {c['action']} {c['id']} {c['name']}: {c['reason']}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
