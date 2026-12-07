"""One step of the lab for one strategy, shared by the past-data test and the live lab.

Uses the contest bot's own books (Ledger) and exit rules (manage_position), so the only differences between
strategies are the ones listed in variants.py.
"""
from datetime import datetime, timedelta, timezone

from bot.ledger import Ledger, manage_position
from bot.lab.signals import FAMILIES
from bot.strategy import initial_stop


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def aggregate(bars, minutes):
    """Group finer candles into `minutes`-wide candles. Returns (finished, forming or None, frac of forming).
    A candle counts as finished once a finer candle from a later bucket exists, or the bucket's time is up."""
    out = []
    for b in bars:
        t = parse(b["t"])
        start = t.replace(minute=t.minute - t.minute % minutes if minutes < 60 else 0, second=0, microsecond=0)
        key = iso(start)
        if out and out[-1]["t"] == key:
            o = out[-1]
            o["h"], o["l"], o["c"], o["v"] = max(o["h"], b["h"]), min(o["l"], b["l"]), b["c"], o["v"] + b["v"]
            o["_end"] = t
        else:
            out.append({"t": key, "o": b["o"], "h": b["h"], "l": b["l"], "c": b["c"], "v": b["v"], "_end": t})
    return out


def split_forming(agg, minutes, now):
    """Split aggregated candles into finished ones and the one still forming at `now`."""
    if not agg:
        return [], None, 1.0
    last_start = parse(agg[-1]["t"])
    clean = [{k: v for k, v in b.items() if k != "_end"} for b in agg]
    if now >= last_start + timedelta(minutes=minutes):
        return clean, None, 1.0
    frac = max((now - last_start).total_seconds() / (minutes * 60), 1 / minutes)
    return clean[:-1], clean[-1], min(frac, 1.0)


def step(ledger, variant, p, now, market, btc_4h, look, btc_trend=None):
    """market: {symbol: {"b15", "frac", "trend", "atr", "base": new fine candles, "bid", "ask"}}.
    look: True if this strategy may look for new buys now. Returns the trades made."""
    trades = []
    prices = {s: (m["bid"] + m["ask"]) / 2 for s, m in market.items() if m.get("bid") and m.get("ask")}

    for sym in list(ledger.positions):
        m = market.get(sym)
        if not m or not m.get("base"):
            continue
        ex = manage_position(ledger.positions[sym], m["base"], m["atr"], now, p)
        if ex:
            price = m["bid"] if ex["reason"] == "time" and m.get("bid") else ex["price"]
            trades.append(ledger.sell(sym, price, ex["reason"], now, p))

    if look:
        fn = FAMILIES[variant["family"]]
        picks = []
        for sym, m in market.items():
            if sym in ledger.positions or ledger.in_cooldown(sym, now) or not m.get("ask") or not m.get("b15"):
                continue
            score = fn({**m, "btc_4h": btc_4h, "btc_trend": btc_trend, "symbol": sym}, p)
            if score is not None:
                picks.append((score, sym))
        for score, sym in sorted(picks, reverse=True):
            if not ledger.can_open(prices, now, p):
                break
            dollars = min(p["position_pct"] * ledger.tradable(prices), ledger.cash)
            if dollars < 10:
                break
            m = market[sym]
            stop = initial_stop(m["ask"] * (1 + p["slippage"]), m["atr"], p)
            trades.append(ledger.buy(sym, m["ask"], dollars, stop, now, p, info={"score": round(score, 4)}))
            ledger.positions[sym]["last_bar"] = m["base"][-1]["t"] if m.get("base") else None
    ledger.can_open(prices, now, p)         # keeps the day's starting balance current
    return trades


def stats(trades, equity_points, start_cash, days):
    """Plain-English report card for one strategy."""
    sells = [t for t in trades if t["side"] == "sell"]
    wins = [t["pnl"] for t in sells if t["pnl"] > 0]
    losses = [t["pnl"] for t in sells if t["pnl"] <= 0]
    peak, dd = start_cash, 0.0
    for e in equity_points:
        peak = max(peak, e)
        dd = min(dd, e / peak - 1)
    end = equity_points[-1] if equity_points else start_cash
    return {
        "value": round(end, 2), "return_pct": round((end / start_cash - 1) * 100, 2),
        "closed": len(sells), "wins": len(wins),
        "win_rate": round(len(wins) / len(sells) * 100, 1) if sells else None,
        "avg_win": round(sum(wins) / len(wins), 2) if wins else None,
        "avg_loss": round(sum(losses) / len(losses), 2) if losses else None,
        "profit_factor": round(sum(wins) / -sum(losses), 2) if losses and sum(losses) < 0 else None,
        "max_drawdown_pct": round(dd * 100, 2),
        "trades_per_day": round(len(sells) / days, 2) if days else None,
    }


def fresh_book(p):
    return Ledger.fresh(p)
