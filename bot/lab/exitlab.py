"""Entries and exits judged separately (Brandon, 2026-12-08: "the most important part the bot can train for is
when to enter a trade and when to exit").

A strategy's result mixes two things: how good its entries were and how good its exits were. A good entry with a bad
exit looks like a bad strategy. So for every entry in the 90-day test this replays a fixed menu of exits on the price
path that actually followed, with the same stop and costs:

  target xR        sell at entry + x times the risk (risk = entry to stop), else stop, else after 48 hours
  hold xh          keep the stop, sell after x hours whatever the price
  target 2R, 12h   both
Each of those with the strategy's own stop and with the stop 1.5x and 2x as far away ("stop x1.5"); R is always the
distance to the stop actually used.

Entry quality, without any exit rule: how often the price went 1R up before 1R down (within 24 hours), compared with
the random-entry controls (Y, Z) which have no edge by design.

Every number is split into learn days (first 2/3 of the test) and check days (last 1/3), so the daily job only acts
on an exit that also won on days it didn't learn from. Shorts are judged on upside-down prices, like everything else.
"""
from datetime import timedelta

from bot.lab.engine import parse

WINDOW = timedelta(hours=48)
FIVE = timedelta(minutes=5)
BASE_MENU = [
    ("target 1R", {"tp": 1.0}), ("target 1.5R", {"tp": 1.5}), ("target 2R", {"tp": 2.0}), ("target 3R", {"tp": 3.0}),
    ("hold 1h", {"hold": 1}), ("hold 4h", {"hold": 4}), ("hold 12h", {"hold": 12}), ("hold 24h", {"hold": 24}),
    ("target 2R, 12h", {"tp": 2.0, "hold": 12}),
]
STOP_WIDTHS = [1.0, 1.5, 2.0]   # Grok's sweep (2026-12-08) says stops are too tight; we check on our own data
MENU = [(n if k == 1.0 else f"{n}, stop x{k:g}", {**r, "stop_x": k}) for k in STOP_WIDTHS for n, r in BASE_MENU]
MIN_RISK = 0.005


def _norm(side, entry, stop, bars, times=None):
    """Long-view prices: shorts upside down (a fall becomes a rise)."""
    ts = times if times is not None else [parse(b["t"]) for b in bars]
    if side != "short":
        return entry, stop, [(t, b["o"], b["h"], b["l"], b["c"]) for t, b in zip(ts, bars)]
    inv = lambda x: 1 / x if x else 0.0
    return inv(entry), inv(stop), [(t, inv(b["o"]), inv(b["l"]), inv(b["h"]), inv(b["c"])) for t, b in zip(ts, bars)]


def replay(entry, stop, path, t0, rule, cost):
    """Net return (fraction) of one exit rule on one long-view path of (start, o, h, l, c) 5-minute candles."""
    risk = (max((entry - stop) / entry, MIN_RISK) if entry else MIN_RISK) * rule.get("stop_x", 1.0)
    if risk >= 0.9:
        risk = 0.9
    stop = entry * (1 - risk)
    tp = entry * (1 + rule["tp"] * risk) if rule.get("tp") else None
    until = t0 + timedelta(hours=rule["hold"]) if rule.get("hold") else t0 + WINDOW
    px = None
    for t, o, h, l, c in path:
        if l <= stop:
            px = min(stop, o)
            break
        if tp and h > tp:
            px = max(tp, o)
            break
        if t + FIVE >= until:
            px = c
            break
    if px is None:
        if not path:
            return None
        px = path[-1][4]
    return px / entry - 1 - 2 * cost


def up_first(entry, stop, path, t0):
    """True if the price went 1R up before 1R down within 24 hours, False if down first, None if neither."""
    risk = max((entry - stop) / entry, MIN_RISK) if entry else MIN_RISK
    up, down = entry * (1 + risk), entry * (1 - risk)
    for t, o, h, l, c in path:
        if t >= t0 + timedelta(hours=24):
            break
        if l <= down:
            return False
        if h >= up:
            return True
    return None


def judge(trade, bars, times=None, cost=0.0):
    """One entry: {"t0", "up_first", rule: net return}. bars: 5-minute candles from the entry on (times: their
    start times, if already parsed)."""
    t0 = parse(trade["ts"])
    entry, stop, path = _norm(trade["side"], float(trade["price"]), float(trade.get("stop") or 0), bars, times)
    if not stop or not entry or stop >= entry:
        stop = entry * (1 - 0.05)
    out = {"t0": t0, "up_first": up_first(entry, stop, path, t0)}
    for h in (4, 24):                       # before costs, no stop: did the price move our way? (direction skill)
        until = t0 + timedelta(hours=h)
        last = None
        for t, o, hi, lo, c in path:
            if t + FIVE > until:
                break
            last = c
        out[f"move_{h}h"] = (last / entry - 1) if last and entry else None
    for name, rule in MENU:
        out[name] = replay(entry, stop, path, t0, rule, cost)
    return out


def _avg(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs) * 100, 3) if xs else None


def summarize(judged, actual, cut):
    """judged: judge() rows. actual: [(entry time, net return fraction)] of the strategy's closed trades.
    Returns entry quality and each exit's average net return per trade (%) on learn and check days."""
    if not judged:
        return {"entries": 0}
    learn = [j for j in judged if j["t0"] < cut]
    check = [j for j in judged if j["t0"] >= cut]
    decided = [j["up_first"] for j in judged if j["up_first"] is not None]
    out = {"entries": len(judged), "learn_n": len(learn), "check_n": len(check),
           "up_first_pct": round(sum(decided) / len(decided) * 100, 1) if decided else None,
           "actual": {"learn": _avg([r for t, r in actual if t < cut]), "check": _avg([r for t, r in actual if t >= cut])},
           "menu": {name: {"learn": _avg([j[name] for j in learn]), "check": _avg([j[name] for j in check]),
                           "all": _avg([j[name] for j in judged])} for name, _ in MENU}}
    out["gross"] = {f"{h}h": {"learn": _avg([j.get(f"move_{h}h") for j in learn]), "check": _avg([j.get(f"move_{h}h") for j in check]),
                              "all": _avg([j.get(f"move_{h}h") for j in judged])} for h in (4, 24)}
    best = max((n for n, _ in MENU if out["menu"][n]["learn"] is not None), key=lambda n: out["menu"][n]["learn"], default=None)
    out["best_learn"] = best
    return out


def settings_for(name, p=None):
    """The lab settings that make a strategy sell by this menu exit (p: the strategy's full settings, for stop widths)."""
    rule = dict(MENU)[name]
    s = {"trail_start_r": 99, "time_stop_min_gain": 1.0, "time_stop_hours": rule.get("hold", 48)}
    if rule.get("tp"):
        s["take_profit_r"] = rule["tp"]
    k = rule.get("stop_x", 1.0)
    if k != 1.0 and p:
        s["stop_atr"] = round(p["stop_atr"] * k, 2)
        s["stop_max"] = round(min(0.3, p["stop_max"] * k), 3)
        if "stop_move_x" in p:          # a family that sets its own stop (us_close_fade): widen that one too; before
            # 2026-12-09 "stop x2" changed only stop_atr, which such a family never uses, so the label was wrong
            s["stop_move_x"] = round(p["stop_move_x"] * k, 2)
            s["stop_min"] = round(min(s["stop_max"], p["stop_min"] * k), 3)
    return s
