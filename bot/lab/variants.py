"""The strategies the lab tests, kept in lab/strategies.json so they can change without touching code or
restarting the server. The daily lab job (bot/lab/manage.py) and Claude add and retire them.

Every strategy starts with $500 of play money and follows the contest bot's house rules (2 trades at a time,
40% each, half of profits to the vault, $250 floor, 10% daily pause, same fees and slippage). Only the entry idea
("family" + settings in "set"), how often it looks for buys ("check_every" minutes: 15 = when a 15-minute
candle closes, 5 or 1 = also while it is forming) or the exit settings differ.

Strategy A is the contest bot's own rules: the yardstick. It is never retired.

Lab strategies (all but A) use looser house rules from "house" in lab/strategies.json, so they can take risks,
lose and keep trading long enough to learn: Brandon asked (2026-12-07) for room for big losses and big wins.
The vault rule (half of every profit locked away) always stays: that one is Brandon's.
"""
import json
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent.parent / "lab" / "strategies.json"
YARDSTICK = "A"
EXTRA_SETTINGS = {"use_trend", "use_btc_filter", "btc_daily", "rsi_max", "spike_pct", "spike_vol", "mom_bars", "mom_pct",
                  "mom_vol", "drop_bars", "drop_pct", "bounce_vol", "rand_pct", "rand_seed",
                  "entry_order", "limit_offset", "limit_wait_min", "maker_fee", "conds",
                  "sm_window", "sm_traders", "sm_usd", "side", "hours", "regime",
                  "need_btc_up", "rank_min", "need_turn", "fund_max", "fng_max",
                  "funding_per_hour", "take_profit_r", "ndx_min", "spx_min", "need_lag", "venue", "flip", "when", "record_features",
                  "at_hour_et", "w_min", "b_min", "coins", "stop_move_x", "chart", "cost_x",
                  "flush_pct", "max_rebound", "fb_vol", "breakeven_r", "breakeven_lock", "fixed_stop",
                  "lvl_mode", "lvl_swing", "lvl_touches", "lvl_tol", "lvl_look", "lvl_rally", "lvl_recent", "lvl_vol", "lvl_chart", "states", "sr_mode", "sr_touches", "sr_n",
                  "cap_look", "cap_drop", "cap_recent", "cap_vol", "lead_bars", "lead_btc", "lag_frac", "lead_turn"}


def load(path=PATH):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return {"strategies": []}


def active(path=PATH):
    return [s for s in load(path).get("strategies", []) if s.get("status", "active") == "active"]


def params_for(variant, base, house=None):
    """Contest settings, then the lab's looser house rules (not for A, which mirrors the contest bot exactly),
    then the strategy's own settings."""
    p = dict(base)
    if variant.get("id") != YARDSTICK:
        p.update(load().get("house", {}) if house is None else house)
    p.update(variant.get("set", {}))
    if p.get("side") == "short":                 # shorts trade as perpetual futures: futures fee and funding
        from bot.lab.shorts import FUNDING_PER_HOUR, PERP_FEE
        p["fee"] = variant.get("set", {}).get("fee", PERP_FEE)
        p.setdefault("funding_per_hour", FUNDING_PER_HOUR)
    return p


VARIANTS = active()
