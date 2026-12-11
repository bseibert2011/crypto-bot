"""Short selling for the lab: betting on prices falling.

Brandon (2026-12-08): we're not tied to Alpaca; if shorting makes money, we short. The legal US way is perpetual
futures (Coinbase's US perps, Kraken), so shorts are modelled like a 1x (no leverage) futures position:
  - fee 0.05% each way (Coinbase advertises from 0.02%; we assume worse), the usual slippage,
  - a small hourly funding cost (shorts often pay it in falling markets),
  - profit = (sell price - buy-back price) x size; at 1x the most a short can lose is its whole stake.

How it works: a falling coin looks like a rising coin if you flip the price upside down (1 / price). Every long
entry idea and the exit logic (stop, trailing stop, time stop) run unchanged on the flipped prices, so a "breakout"
short is a break *below* the recent low, a trailing stop follows the price *down*, and so on. Only the money
side is worked out on real prices.
"""
from datetime import datetime, timedelta
from bot.lab.context import STOCK_KEYS

from bot.ledger import Ledger

PERP_FEE = 0.0005
FUNDING_PER_HOUR = 0.00001         # 0.001% an hour of the position's size


def flip(b):
    return {"t": b["t"], "o": 1 / b["o"], "h": 1 / b["l"], "l": 1 / b["h"], "c": 1 / b["c"], "v": b["v"]}


def flip_bars(bars):
    return [flip(b) for b in bars or [] if b["o"] and b["h"] and b["l"] and b["c"]]


def judge_exit(t, bars, now):
    """The after-sale check (bot/afterexit.py) for any close. A long's sale is judged as is; a short's buy-back
    ("cover") on upside-down prices, so "sold too early" means the price kept falling 1R after we bought back, and
    "good exit" that it rose 1R first (rescuer 2026-12-11: covers were never judged, so the 90-day test showed no
    exit verdicts for any of its ~40 shorts and the learned-exits step never looked at them)."""
    from bot import afterexit
    if t.get("side") != "cover":
        return afterexit.judge(t, bars, now)
    inv = lambda v: 1 / float(v) if v not in (None, "", 0) and float(v) else None
    row = {**t, "price": inv(t["price"]), "entry": inv(t.get("entry")), "first_stop": inv(t.get("first_stop"))}
    return afterexit.judge(row, flip_bars(bars), now)


def flip_events(ev):
    swap = {"buy": "sell", "sell": "buy", "close long": "close short", "close short": "close long"}
    return [{**e, "action": swap.get(e["action"], e["action"])} for e in ev or []]


def flip_ctx(c):
    """Market context seen upside down: crowded longs look like crowded shorts, greed like fear, strongest like
    weakest, a new 20-day low like a new 20-day high."""
    if not c:
        return c
    inv = lambda v: None if v is None else 1 / (1 + v) - 1
    neg = lambda v: None if v is None else -v
    return {**c, "funding": neg(c.get("funding")), "premium": neg(c.get("premium")),
            "fng": None if c.get("fng") is None else 100 - c["fng"],
            "ret3": inv(c.get("ret3")), "ret7": inv(c.get("ret7")), "ret30": inv(c.get("ret30")), "ma50": inv(c.get("ma50")),
            "btc_regime": inv(c.get("btc_regime")), "rank7": None if c.get("rank7") is None else 1 - c["rank7"],
            "dhigh20": inv(c.get("dlow20")), "dlow20": inv(c.get("dhigh20")),
            **{k: inv(c.get(k)) for k in STOCK_KEYS if k in c}}


def mirror(m, btc_4h, btc_trend):
    """The market snapshot as a long-only signal sees it when looking for shorts."""
    out = dict(m)
    out["b15"] = flip_bars(m.get("b15"))
    out["base"] = flip_bars(m.get("base"))
    if m.get("_lvl") is not None:            # the bigger chart a level strategy draws its line on
        out["_lvl"] = flip_bars(m["_lvl"])
    out["trend"] = None if m.get("trend") is None else not m["trend"]
    out["smart"] = flip_events(m.get("smart"))
    out["ctx"] = flip_ctx(m.get("ctx"))
    if m.get("bid") and m.get("ask"):
        out["bid"], out["ask"] = 1 / m["ask"], 1 / m["bid"]
    return out, (None if btc_4h is None else 1 / (1 + btc_4h) - 1), (None if btc_trend is None else not btc_trend)


def short_stop(entry, atr_value, p):
    dist = p["stop_atr"] * atr_value / entry if atr_value else p["stop_max"]
    return entry * (1 + min(max(dist, p["stop_min"]), p["stop_max"]))


class LabLedger(Ledger):
    """The contest bot's books plus short positions (lab only; the contest bot never uses this)."""

    def _short_value(self, pos, price):
        return max(pos["qty"] * (2 * pos["entry"] - price), 0.0)

    def tradable(self, prices):
        total = self.cash
        for s, pos in self.positions.items():
            px = prices.get(s, pos["entry"])
            total += self._short_value(pos, px) if pos.get("side") == "short" else pos["qty"] * px
        return total

    def open_short(self, symbol, bid, dollars, stop, when, p, info=None):
        entry = bid * (1 - p["slippage"])
        qty = dollars * (1 - p["fee"]) / entry
        self.cash -= dollars
        inv_entry, inv_stop = 1 / entry, 1 / stop
        self.positions[symbol] = {
            "side": "short", "qty": qty, "entry": entry, "cost": dollars, "stop": stop, "first_stop": stop,
            "risk_pct": stop / entry - 1, "high": entry, "trailing": False, "opened": when.isoformat(),
            "last_bar": None, "mfe": 0.0, "mae": 0.0, "info": info or {},
            # the same position seen upside down, for the long-only exit logic
            "inv": {"entry": inv_entry, "stop": inv_stop, "first_stop": inv_stop, "risk_pct": 1 - inv_stop / inv_entry,
                    "high": inv_entry, "trailing": False, "opened": when.isoformat(), "last_bar": None,
                    "mfe": 0.0, "mae": 0.0, "qty": qty}}
        return {"ts": when.isoformat(), "symbol": symbol, "side": "short", "price": entry, "qty": qty,
                "dollars": dollars, "stop": stop, **(info or {})}

    def sell(self, symbol, price, reason, when, p):
        pos = self.positions.get(symbol)
        if not pos or pos.get("side") != "short":
            return super().sell(symbol, price, reason, when, p)
        self.positions.pop(symbol)
        fill = price * (1 + p["slippage"])
        held_h = (when - datetime.fromisoformat(pos["opened"])).total_seconds() / 3600
        funding = pos["qty"] * pos["entry"] * p.get("funding_per_hour", FUNDING_PER_HOUR) * held_h
        proceeds = max(self._short_value(pos, fill) - pos["qty"] * fill * p["fee"] - funding, 0.0)
        pnl = proceeds - pos["cost"]
        to_vault = pnl * p["vault_share"] if pnl > 0 else 0.0
        self.vault += to_vault
        self.cash += proceeds - to_vault
        if pnl < 0:
            self.cooldown[symbol] = (when + timedelta(hours=p["cooldown_hours_after_loss"])).isoformat()
        inv = pos["inv"]
        return {"ts": when.isoformat(), "symbol": symbol, "side": "cover", "price": fill, "qty": pos["qty"],
                "dollars": proceeds, "pnl": pnl, "pnl_pct": pnl / pos["cost"], "reason": reason,
                "to_vault": to_vault, "held_hours": round(held_h, 2), "entry": pos["entry"],
                "mfe": inv["mfe"], "mae": inv["mae"], "first_stop": pos["first_stop"], "trailed": inv["trailing"],
                "funding": round(funding, 4)}

    def open_pnl_pct(self, symbol, price):
        pos = self.positions[symbol]
        if pos.get("side") == "short":
            return self._short_value(pos, price) / pos["cost"] - 1
        return pos["qty"] * price / pos["cost"] - 1
