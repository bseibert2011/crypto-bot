"""The strategies the lab tests, kept in lab/strategies.json so they can change without touching code or
restarting the server. The daily lab job (bot/lab/manage.py) and Claude add and retire them.

Every strategy starts with $500 of play money and follows the contest bot's house rules (2 trades at a time,
40% each, half of profits to the vault, $250 floor, 10% daily pause, same fees and slippage). Only the entry idea
("family" + settings in "set"), how often it looks for buys ("check_every" minutes: 15 = when a 15-minute
candle closes, 5 or 1 = also while it is forming) or the exit settings differ.

Strategy A is the contest bot's own rules: the yardstick. It is never retired.
"""
import json
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent.parent / "lab" / "strategies.json"
YARDSTICK = "A"
EXTRA_SETTINGS = {"use_trend", "use_btc_filter", "btc_daily", "rsi_max", "spike_pct", "spike_vol"}


def load(path=PATH):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return {"strategies": []}


def active(path=PATH):
    return [s for s in load(path).get("strategies", []) if s.get("status", "active") == "active"]


def params_for(variant, base):
    p = dict(base)
    p.update(variant.get("set", {}))
    return p


VARIANTS = active()
