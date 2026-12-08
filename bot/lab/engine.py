"""One step of the lab for one strategy, shared by the past-data test and the live lab.

Uses the contest bot's own books (Ledger) and exit rules (manage_position), so the only differences between
strategies are the ones listed in variants.py.
"""
from datetime import datetime, timedelta, timezone

from bot.ledger import manage_position
from bot.lab import venue
from bot.lab.context import regime as regime_of
from bot.lab.sessions import hours_ok
from bot.lab.shorts import LabLedger, flip_bars, mirror, short_stop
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


MAKER_FEE = 0.0015        # Alpaca's fee for limit orders that wait on the book (market orders: 0.25%)


def _fill_limits(ledger, pending, p, now, market):
    """Limit buys waiting on the book: filled at the limit price once the price trades below it (not just touches,
    since other orders at that price may be ahead of ours); cancelled when their time runs out."""
    trades = []
    for sym, o in list(pending.items()):
        m = market.get(sym) or {}
        fresh = [b for b in m.get("base") or [] if b["t"] >= o["placed_bar"]]
        hit = next((b for b in fresh if b["l"] < o["limit"]), None)
        if hit and sym not in ledger.positions:
            pending.pop(sym)
            dollars = min(o["dollars"], ledger.cash)
            if dollars >= 10:
                stop = initial_stop(o["limit"], m.get("atr") or o["atr"], p)
                pv = venue.params(p, sym, o["limit"])
                fee = pv["fee"] if p.get("venue") == "cb_futures" else p.get("maker_fee", MAKER_FEE)
                t = ledger.buy(sym, o["limit"], dollars, stop, now, {**pv, "slippage": 0.0, "fee": fee},
                               info={"score": o["score"], "order": "limit", "waited_min": round((now - parse(o["placed"])).total_seconds() / 60, 1)})
                ledger.positions[sym]["last_bar"] = hit["t"]
                trades.append(t)
        elif now >= parse(o["expires"]):
            pending.pop(sym)
    return trades


def step(ledger, variant, p, now, market, btc_4h, look, btc_trend=None, pending=None):
    """market: {symbol: {"b15", "frac", "trend", "atr", "base": new fine candles, "bid", "ask"}}.
    look: True if this strategy may look for new buys now. pending: this strategy's waiting limit buys (dict, kept
    between calls) when it buys with limit orders ("entry_order": "limit"). Returns the trades made."""
    trades = []
    short = p.get("side") == "short"
    limit = p.get("entry_order") == "limit" and not short      # shorts use market orders
    pending = {} if pending is None else pending
    prices = {s: (m["bid"] + m["ask"]) / 2 for s, m in market.items() if m.get("bid") and m.get("ask")}

    for sym in list(ledger.positions):
        m = market.get(sym)
        if not m or not m.get("base"):
            continue
        pos = ledger.positions[sym]
        if pos.get("side") == "short":          # run the exit logic on upside-down prices
            inv, mid = pos["inv"], prices.get(sym) or m["base"][-1]["c"]
            ex = manage_position(inv, flip_bars(m["base"]), (m["atr"] / mid ** 2) if m.get("atr") and mid else None, now, p)
            pos["stop"], pos["trailing"] = 1 / inv["stop"], inv["trailing"]
            if ex:
                price = m["ask"] if ex["reason"] == "time" and m.get("ask") else 1 / ex["price"]
                trades.append(ledger.sell(sym, price, ex["reason"], now, venue.params(p, sym, price, pos, now)))
            continue
        ex = manage_position(pos, m["base"], m["atr"], now, p)
        if ex:
            price = m["bid"] if ex["reason"] == "time" and m.get("bid") else ex["price"]
            trades.append(ledger.sell(sym, price, ex["reason"], now, venue.params(p, sym, price, pos, now)))

    if limit:
        trades += _fill_limits(ledger, pending, p, now, market)

    if look and not hours_ok(now, p.get("hours")):     # outside this strategy's trading hours: no new trades
        look = False
    mood = regime_of(((market.get("BTC/USD") or {}).get("ctx") or {}).get("btc_regime"))
    if look and p.get("regime") and mood not in p["regime"]:   # wrong market mood for this strategy
        look = False
    if look:
        fn = FAMILIES[variant["family"]]
        picks = []
        for sym, m in market.items():
            if sym in ledger.positions or sym in pending or ledger.in_cooldown(sym, now) or not m.get("ask") or not m.get("b15"):
                continue
            if p.get("venue") == "cb_futures" and not venue.listed(sym):    # no Coinbase futures contract: can't trade it
                continue
            if short:
                mm, b4, bt = mirror(m, btc_4h, btc_trend)
                score = fn({**mm, "btc_4h": b4, "btc_trend": bt, "symbol": sym, "now": now}, p)
            else:
                score = fn({**m, "btc_4h": btc_4h, "btc_trend": btc_trend, "symbol": sym, "now": now}, p)
            if score is not None:
                picks.append((score, sym))
        for score, sym in sorted(picks, reverse=True):
            if not ledger.can_open(prices, now, p) or len(ledger.positions) + len(pending) >= p["max_positions"]:
                break
            free = ledger.cash - sum(o["dollars"] for o in pending.values())
            dollars = min(p["position_pct"] * ledger.tradable(prices), free)
            if dollars < 10:
                break
            m = market[sym]
            if short:
                if not m.get("bid"):
                    continue
                pv = venue.params(p, sym, m["bid"])
                stop = short_stop(m["bid"] * (1 - pv["slippage"]), m["atr"], p)
                trades.append(ledger.open_short(sym, m["bid"], dollars, stop, now, pv, info={"score": round(score, 4), "regime": mood}))
                last = m["base"][-1]["t"] if m.get("base") else None
                ledger.positions[sym]["last_bar"] = ledger.positions[sym]["inv"]["last_bar"] = last
                continue
            if limit:                         # post a buy at (or below) the bid and wait for the price to come to it
                px = m["bid"] or m["ask"]
                last = m["base"][-1]["t"] if m.get("base") else iso(now)
                nxt = iso(parse(last) + timedelta(minutes=1)) if m.get("base") else iso(now)
                pending[sym] = {"limit": px * (1 - p.get("limit_offset", 0.0)), "dollars": dollars, "atr": m["atr"],
                                "score": round(score, 4), "placed": iso(now), "placed_bar": nxt,
                                "expires": iso(now + timedelta(minutes=p.get("limit_wait_min", 15)))}
                continue
            pv = venue.params(p, sym, m["ask"])
            stop = initial_stop(m["ask"] * (1 + pv["slippage"]), m["atr"], p)
            trades.append(ledger.buy(sym, m["ask"], dollars, stop, now, pv, info={"score": round(score, 4), "regime": mood}))
            ledger.positions[sym]["last_bar"] = m["base"][-1]["t"] if m.get("base") else None
    ledger.can_open(prices, now, p)         # keeps the day's starting balance current
    return trades


def stats(trades, equity_points, start_cash, days):
    """Plain-English report card for one strategy."""
    sells = [t for t in trades if t["side"] in ("sell", "cover")]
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
    return LabLedger.fresh(p)
