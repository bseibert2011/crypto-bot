"""The bot's own books: cash, vault, open positions, fills with fees and slippage."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from bot.strategy import trail_multiple

ET = ZoneInfo("America/New_York")


class Ledger:
    def __init__(self, d):
        self.cash = d["cash"]
        self.vault = d["vault"]
        self.positions = d["positions"]
        self.day = d.get("day")
        self.day_start = d.get("day_start")
        self.cooldown = d.get("cooldown", {})   # symbol -> iso time it ends

    @classmethod
    def fresh(cls, p):
        return cls({"cash": p["start_cash"], "vault": 0.0, "positions": {}})

    def to_dict(self):
        return {"cash": self.cash, "vault": self.vault, "positions": self.positions,
                "day": self.day, "day_start": self.day_start, "cooldown": self.cooldown}

    def tradable(self, prices):
        return self.cash + sum(pos["qty"] * prices.get(s, pos["entry"]) for s, pos in self.positions.items())

    def equity(self, prices):
        return self.tradable(prices) + self.vault

    def can_open(self, prices, now, p):
        t = self.tradable(prices)
        key = now.astimezone(ET).date().isoformat()
        if self.day != key:
            self.day, self.day_start = key, t
        # floor on TOTAL value, vault included, re-checked every cycle (Brandon, 2026-12-09): on trading money alone,
        # banking half of each win into the vault could stop the bot for good while it was still ahead
        if t + self.vault <= p["floor"] or len(self.positions) >= p["max_positions"]:
            return False
        return t >= self.day_start * (1 - p["daily_halt_pct"])

    def in_cooldown(self, symbol, now):
        end = self.cooldown.get(symbol)
        return bool(end) and now < datetime.fromisoformat(end)

    def buy(self, symbol, ask, dollars, stop, when, p, info=None):
        entry = ask * (1 + p["slippage"])
        qty = dollars * (1 - p["fee"]) / entry
        self.cash -= dollars
        self.positions[symbol] = {
            "qty": qty, "entry": entry, "cost": dollars, "stop": stop, "first_stop": stop,
            "risk_pct": (entry - stop) / entry, "high": entry, "trailing": False,
            "opened": when.isoformat(), "last_bar": None, "mfe": 0.0, "mae": 0.0, "info": info or {}}
        return {"ts": when.isoformat(), "symbol": symbol, "side": "buy", "price": entry, "qty": qty,
                "dollars": dollars, "stop": stop, **(info or {})}

    def sell(self, symbol, price, reason, when, p):
        pos = self.positions.pop(symbol)
        fill = price * (1 - p["slippage"])
        proceeds = pos["qty"] * fill * (1 - p["fee"])
        pnl = proceeds - pos["cost"]
        to_vault = pnl * p["vault_share"] if pnl > 0 else 0.0
        self.vault += to_vault
        self.cash += proceeds - to_vault
        if pnl < 0:
            self.cooldown[symbol] = (when + timedelta(hours=p["cooldown_hours_after_loss"])).isoformat()
        held_h = (when - datetime.fromisoformat(pos["opened"])).total_seconds() / 3600
        return {"ts": when.isoformat(), "symbol": symbol, "side": "sell", "price": fill, "qty": pos["qty"],
                "dollars": proceeds, "pnl": pnl, "pnl_pct": pnl / pos["cost"], "reason": reason,
                "to_vault": to_vault, "held_hours": round(held_h, 2), "entry": pos["entry"],
                "mfe": pos["mfe"], "mae": pos["mae"], "first_stop": pos["first_stop"], "trailed": pos["trailing"]}


def manage_position(pos, new_bars, atr_value, now, p):
    """Walk completed 15-min bars not yet seen. Returns {"price", "reason"} to exit, else None.
    Within each bar the stop is checked before the bar's high can raise it (conservative)."""
    bars = [b for b in new_bars if pos["last_bar"] is None or b["t"] > pos["last_bar"]]
    for b in bars:
        pos["last_bar"] = b["t"]
        pos["mae"] = min(pos["mae"], b["l"] / pos["entry"] - 1)
        if b["l"] <= pos["stop"]:
            return {"price": min(pos["stop"], b["o"]), "reason": "trail" if pos["trailing"] else "stop"}
        if p.get("take_profit_r"):          # fixed profit target (lab only; the contest bot has none)
            target = pos["entry"] * (1 + p["take_profit_r"] * pos["risk_pct"])
            if b["h"] > target:
                pos["high"] = max(pos["high"], b["h"])
                pos["mfe"] = max(pos["mfe"], b["h"] / pos["entry"] - 1)
                return {"price": max(target, b["o"]), "reason": "target"}
        pos["high"] = max(pos["high"], b["h"])
        gain = pos["high"] / pos["entry"] - 1
        pos["mfe"] = max(pos["mfe"], gain)
        if gain >= p["trail_start_r"] * pos["risk_pct"] and atr_value:
            pos["trailing"] = True
            pos["stop"] = max(pos["stop"], pos["high"] - trail_multiple(gain, p) * atr_value)
        if p.get("breakeven_r") and gain >= p["breakeven_r"] * pos["risk_pct"]:   # lab only; the contest bot has none
            pos["stop"] = max(pos["stop"], pos["entry"] * (1 + p.get("breakeven_lock", 0.003)))
    if bars:
        held = now - datetime.fromisoformat(pos["opened"])
        last = bars[-1]["c"]
        if held >= timedelta(hours=p["time_stop_hours"]) and last / pos["entry"] - 1 < p["time_stop_min_gain"]:
            return {"price": last, "reason": "time"}
    return None
