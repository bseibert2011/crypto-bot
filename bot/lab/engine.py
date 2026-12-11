"""One step of the lab for one strategy, shared by the past-data test and the live lab.

Uses the contest bot's own books (Ledger) and exit rules (manage_position), so the only differences between
strategies are the ones listed in variants.py.
"""
from datetime import datetime, timedelta, timezone

from bot.indicators import atr
from bot.ledger import manage_position
from bot.lab import venue

DEPLOY_KEYS = ["mom_1h", "mom_4h", "vol_ratio", "squeeze", "rsi", "btc_4h", "hour", "fng", "ret7", "rank7", "btc_regime",
               "ma50", "vol_d", "funding", "spx_day", "vix_day", "oi_24h"]


def moves_features(*a):
    from bot.lab.moves import features          # imported late: moves imports signals, which engine also uses
    return features(*a)


def _feats(m, btc_4h):
    """The study's measurements for this coin now (cached for the step: every strategy sees the same candles)."""
    key = (m["b15"][-1]["t"] if m.get("b15") else None, m.get("frac"))
    if m.get("_fk") != key:
        m["_fk"], m["_f"] = key, moves_features(m["b15"], m.get("frac", 1.0), btc_4h, m.get("ctx"))
    return m["_f"]
from bot.lab.context import regime as regime_of
from bot.lab.sessions import hours_ok
from bot.lab.shorts import LabLedger, flip_bars, mirror, short_stop
from bot.lab.signals import FAMILIES, NEEDS_BTC, STOPS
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
        if minutes < 60:
            start = t.replace(minute=t.minute - t.minute % minutes, second=0, microsecond=0)
        else:                                  # 60 = hourly, 240 = 4-hour candles (00, 04, 08 ... UTC)
            start = t.replace(hour=t.hour - t.hour % (minutes // 60), minute=0, second=0, microsecond=0)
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


CHARTS = (15, 60, 240)        # chart sizes a strategy can read (setting "chart", minutes; default 15)


def chart_view(m, minutes, now, p, n=60):
    """The snapshot as seen on a `minutes`-wide chart (Brandon, 2026-12-09: a strategy may only work on one chart size,
    on many coins): its signal, stop size (ATR) and trailing stop use these candles; stops are still checked on the
    fine candles. Past tests get the candles from the coin's history (m["_c"].chart); the live lab builds them from its
    1-hour and 15-minute candles."""
    cache = m.setdefault("_cv", {})
    if (minutes, now, n) in cache:
        return cache[(minutes, now, n)]
    c = m.get("_c")
    if c is not None and hasattr(c, "chart"):
        bars, frac = c.chart(now, minutes, n)
    else:
        done15 = m.get("_done") or m.get("b15") or []
        h1 = m.get("_1h") or []
        d1 = m.get("_1d") if minutes >= 1440 else None      # daily candles (live lab, for daily levels)
        src = list(d1 or [])
        cut = (parse(src[-1]["t"]) + timedelta(days=1)) if src else None
        src += [b for b in h1 if cut is None or parse(b["t"]) >= cut]
        cut = (parse(src[-1]["t"]) + timedelta(hours=1)) if src else cut
        src += [b for b in done15 if cut is None or parse(b["t"]) >= cut]
        if m.get("_forming"):
            src.append(m["_forming"])
        done, forming, frac = split_forming(aggregate(src, minutes), minutes, now)
        bars = done[-n:] + ([forming] if forming else [])
    fin = bars[:-1] if frac < 1 else bars
    a = atr(fin[-15:], p["atr_period"]) if len(fin) >= 3 else None
    view = {**m, "b15": bars, "frac": frac, "atr": a or m.get("atr")}
    view.pop("_cv", None)
    cache[(minutes, now, n)] = view
    return view


MAKER_FEE = 0.0015        # Alpaca's fee for limit orders that wait on the book (market orders: 0.25%)


def _own_stop(p, dist):
    """Settings that put the stop exactly `dist` away (a family that sets each trade's stop, signals.STOPS)."""
    return p if dist is None else {**p, "stop_atr": 0.0, "stop_min": dist, "stop_max": dist}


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
                stop = initial_stop(o["limit"], m.get("atr") or o["atr"], _own_stop(p, o.get("stop_pct")))
                pv = venue.params(p, sym, o["limit"])
                fee = pv["fee"] if p.get("venue") == "cb_futures" else p.get("maker_fee", MAKER_FEE)
                t = ledger.buy(sym, o["limit"], dollars, stop, now, {**pv, "slippage": 0.0, "fee": fee},
                               info={"score": o["score"], "order": "limit", "waited_min": round((now - parse(o["placed"])).total_seconds() / 60, 1)})
                ledger.positions[sym]["last_bar"] = hit["t"]
                trades.append(t)
        elif now >= parse(o["expires"]):
            pending.pop(sym)
    return trades


def step(ledger, variant, p, now, market, btc_4h, look, btc_trend=None, pending=None, raw=None):
    """market: {symbol: {"b15", "frac", "trend", "atr", "base": new fine candles, "bid", "ask"}}.
    look: True if this strategy may look for new buys now. pending: this strategy's waiting limit buys (dict, kept
    between calls) when it buys with limit orders ("entry_order": "limit"). raw: a list to which every signal is
    added, also on coins the account rules keep it from trading (bot/lab/rawsignals.py). Returns the trades made."""
    trades = []
    if p.get("lvl_chart"):              # support/resistance drawn on a bigger chart than the one the strategy trades on
        lv = {}
        for sym, m in market.items():
            v = chart_view(m, p["lvl_chart"], now, p, min(250, max(60, p.get("lvl_look", 60))))
            lv[sym] = v["b15"] if v["frac"] >= 1 else v["b15"][:-1]       # finished candles only
    if p.get("chart", 15) != 15:
        market = {sym: chart_view(m, p["chart"], now, p) for sym, m in market.items()}
    if p.get("lvl_chart"):
        market = {sym: {**m, "_lvl": lv.get(sym)} for sym, m in market.items()}
    short = p.get("side") == "short"
    sig_short = short != bool(p.get("flip"))                    # flip: short at a long signal (or buy at a short signal)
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
        stop_fn = None if p.get("fixed_stop") else STOPS.get(variant["family"])   # fixed_stop: one stop for all trades
        btc_b15 = (market.get("BTC/USD") or {}).get("b15") if variant["family"] in NEEDS_BTC else None
        if btc_b15 and sig_short:
            btc_b15 = flip_bars(btc_b15)
        picks = []
        for sym, m in market.items():
            blocked = sym in ledger.positions or sym in pending or ledger.in_cooldown(sym, now)
            if (blocked and raw is None) or not m.get("ask") or not m.get("b15"):
                continue
            if p.get("venue") == "cb_futures" and not venue.listed(sym):    # no Coinbase futures contract: can't trade it
                continue
            if p.get("coins") and sym not in p["coins"]:                   # a strategy limited to some coins
                continue
            if p.get("states") and m.get("mkt_state") not in p["states"]:
                continue                         # a market specialist: only in its kinds of market (bot/lab/regime.py)
            f = None
            if p.get("when"):                    # only trade in the conditions this version learned (deploy map)
                f = _feats(m, btc_4h)
                if not (f and all(f.get(k) is not None and lo <= f[k] < hi for k, lo, hi in p["when"])):
                    continue
            if sig_short:
                mm, b4, bt = mirror(m, btc_4h, btc_trend)
                snap = {**mm, "btc_4h": b4, "btc_trend": bt, "symbol": sym, "now": now, "btc_b15": btc_b15}
            else:
                snap = {**m, "btc_4h": btc_4h, "btc_trend": btc_trend, "symbol": sym, "now": now, "btc_b15": btc_b15}
            score = fn(snap, p)
            if score is not None and raw is not None:     # the raw signal test: every signal, whatever the account rules
                dist = stop_fn(snap, p) if stop_fn else None
                px_raw = m.get("bid") if short else m.get("ask")
                if px_raw:
                    rs = (short_stop(px_raw, m["atr"], _own_stop(p, dist)) if short
                          else initial_stop(px_raw, m["atr"], _own_stop(p, dist)))
                    raw.append({"t": now, "sym": sym, "side": "short" if short else "long", "price": px_raw, "stop": rs,
                                "atr": m.get("atr")})
            if blocked:
                continue
            if score is not None:
                if f is None and p.get("record_features", True):
                    f = _feats(m, btc_4h)
                picks.append((score, sym, f, stop_fn(snap, p) if stop_fn else None))
        for score, sym, f, dist in sorted(picks, key=lambda x: (x[0], x[1]), reverse=True):
            fi = {k: round(f[k], 5) for k in DEPLOY_KEYS if f and f.get(k) is not None}
            if not ledger.can_open(prices, now, p) or len(ledger.positions) + len(pending) >= p["max_positions"]:
                break
            free = ledger.cash - sum(o["dollars"] for o in pending.values())
            dollars = min(p["position_pct"] * ledger.tradable(prices), free)
            if dollars < 10:
                break
            m = market[sym]
            px_in = m.get("bid") if short else (m.get("ask") or m.get("bid"))
            if px_in:                         # a futures account trades whole contracts only
                dollars = venue.whole_contracts(p, sym, px_in, dollars)
                if dollars <= 0:
                    continue                  # smaller than one contract: can't be placed
            if short:
                if not m.get("bid"):
                    continue
                pv = venue.params(p, sym, m["bid"])
                stop = short_stop(m["bid"] * (1 - pv["slippage"]), m["atr"], _own_stop(p, dist))
                trades.append(ledger.open_short(sym, m["bid"], dollars, stop, now, pv, info={"score": round(score, 4), "regime": mood, "f": fi}))
                last = m["base"][-1]["t"] if m.get("base") else None
                ledger.positions[sym]["last_bar"] = ledger.positions[sym]["inv"]["last_bar"] = last
                continue
            if limit:                         # post a buy at (or below) the bid and wait for the price to come to it
                px = m["bid"] or m["ask"]
                last = m["base"][-1]["t"] if m.get("base") else iso(now)
                nxt = iso(parse(last) + timedelta(minutes=1)) if m.get("base") else iso(now)
                pending[sym] = {"limit": px * (1 - p.get("limit_offset", 0.0)), "dollars": dollars, "atr": m["atr"],
                                "score": round(score, 4), "placed": iso(now), "placed_bar": nxt, "stop_pct": dist,
                                "expires": iso(now + timedelta(minutes=p.get("limit_wait_min", 15)))}
                continue
            pv = venue.params(p, sym, m["ask"])
            stop = initial_stop(m["ask"] * (1 + pv["slippage"]), m["atr"], _own_stop(p, dist))
            trades.append(ledger.buy(sym, m["ask"], dollars, stop, now, pv, info={"score": round(score, 4), "regime": mood, "f": fi}))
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
