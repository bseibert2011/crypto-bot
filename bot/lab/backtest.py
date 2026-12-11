"""Replay months of past Coinbase prices through every lab strategy, in 5-minute steps.

    python -m bot.lab.backtest --days 90

Writes lab/backtest/results.json and lab/backtest/README.md. Runs on GitHub Actions (workflow "lab backtest"),
because GitHub can reach the price history quickly.

Honest limits: steps are 5 minutes, so stops are checked against each 5-minute candle's low (fills at the stop,
or the candle's open if price gapped through it); "every 1 min" strategies are live-lab only; fills use the last
price plus the usual slippage and fees, with no extra spread.
"""
import argparse
import bisect
import json
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot import afterexit, entrycheck
from bot.data import AlpacaData, market_data
from bot.indicators import atr
from bot.lab import exitlab, rawsignals, review, scorecard, venue
from bot.lab.engine import aggregate, fresh_book, iso, parse, stats, step
from bot.lab.montecarlo import from_trades as stress_test
from bot.lab.sessions import check_stats
from bot.lab.shorts import judge_exit
from bot.lab.variants import active, params_for

ROOT = Path(__file__).resolve().parent.parent.parent
WARMUP_DAYS = 9          # enough history for the 200-hour Bitcoin average before trading starts
STEP = timedelta(minutes=5)

CHECK_DAYS = 30                 # the last 30 days are kept for checking what was learned


def fetch_history(data, symbols, start, end, timeframe="5Min", batch=6):
    """Candles for each symbol from start to end (bot/lab/cache.py keeps them between runs)."""
    if not isinstance(data, AlpacaData):              # Coinbase: one coin at a time, it pages by itself
        out = {}
        for s in symbols:
            out[s] = data.bars([s], timeframe, start, end).get(s) or []
            print(f"  fetched {s}: {len(out[s])} candles", flush=True)
        return {s: v for s, v in out.items() if v}
    out = {s: [] for s in symbols}
    for i in range(0, len(symbols), batch):
        group = symbols[i:i + batch]
        params = {"symbols": ",".join(group), "timeframe": timeframe, "limit": 10000,
                  "start": iso(start), "end": iso(end)}
        token = None
        for _ in range(2000):
            if token:
                params["page_token"] = token
            j = data._get("/bars", params)
            if not j:
                break
            for s, bars in (j.get("bars") or {}).items():
                out.setdefault(s, []).extend(bars)
            token = j.get("next_page_token")
            if not token:
                break
            time.sleep(0.35)                 # stay well under Alpaca's free rate limit
        print(f"  fetched {', '.join(group)}", flush=True)
    return {s: sorted(v, key=lambda b: b["t"]) for s, v in out.items() if v}


def _ema_series(closes, period):
    k, out, e = 2 / (period + 1), [], None
    for c in closes:
        e = c if e is None else c * k + e * (1 - k)
        out.append(e)
    return out


class Coin:
    """Pointers into one coin's history so each step only looks at what was known then."""
    def __init__(self, b5, step=STEP):
        self.b5, self.step = b5, step
        self.t5 = [parse(b["t"]) for b in b5]
        self.b15 = [{k: v for k, v in b.items() if k != "_end"} for b in aggregate(b5, 15)]
        self.t15 = [parse(b["t"]) for b in self.b15]
        h = aggregate(b5, 60)
        self.c1h = [b["c"] for b in h]
        self.t1h = [parse(b["t"]) for b in h]
        self.ema1h = _ema_series(self.c1h, 50)
        self.ema200 = _ema_series(self.c1h, 200)
        self.i5 = self.k15 = self.k1h = 0
        self._charts = {}
        self.atr_k, self.atr_v = -1, None

    def advance(self, now):
        """Move pointers so everything up to `now` (a 5-minute close) is known. Returns the new 5-min candle or None."""
        new = None
        while self.i5 < len(self.b5) and self.t5[self.i5] + self.step <= now:
            new = self.b5[self.i5] if self.t5[self.i5] + self.step == now else new
            self.i5 += 1
        while self.k15 < len(self.b15) and self.t15[self.k15] + timedelta(minutes=15) <= now:
            self.k15 += 1
        while self.k1h < len(self.t1h) and self.t1h[self.k1h] + timedelta(hours=1) <= now:
            self.k1h += 1
        return new

    def after(self, t0):
        """5-minute candles in the 24 hours after t0 (for judging exits)."""
        i = bisect.bisect_left(self.t5, t0)
        j = bisect.bisect_left(self.t5, t0 + afterexit.WINDOW)
        return self.b5[i:j]

    def around(self, t0, before, after, times=False):
        """5-minute candles from `before` ahead of t0 to `after` past it (for judging buys). times=True also returns
        their start times (already parsed: much faster than parsing each candle again)."""
        i = bisect.bisect_left(self.t5, t0 - before)
        j = bisect.bisect_left(self.t5, t0 + after)
        return (self.b5[i:j], self.t5[i:j]) if times else self.b5[i:j]

    def last_close(self):
        return self.b5[self.i5 - 1]["c"] if self.i5 else None

    def chart(self, now, minutes, n=60):
        """Finished `minutes`-wide candles (last n) plus the one forming, built from the 15-min candles known at `now`.
        Returns (candles, frac of the forming one; 1.0 if none is forming)."""
        if minutes not in self._charts:
            agg = [{k: v for k, v in b.items() if k != "_end"} for b in aggregate(self.b15, minutes)]
            self._charts[minutes] = (agg, [parse(b["t"]) for b in agg])
        bars, starts = self._charts[minutes]
        if not self.k15:
            return [], 1.0
        upto = self.t15[self.k15 - 1] + timedelta(minutes=15)          # end of the last finished 15-min candle
        j = bisect.bisect_right(starts, upto - timedelta(minutes=minutes))
        done = bars[max(0, j - n):j]
        if j < len(starts) and starts[j] < upto:
            part = self.b15[bisect.bisect_left(self.t15, starts[j]):self.k15]
            if part:
                f = {"t": bars[j]["t"], "o": part[0]["o"], "h": max(b["h"] for b in part), "l": min(b["l"] for b in part),
                     "c": part[-1]["c"], "v": sum(b["v"] for b in part)}
                return done + [f], min(1.0, max((now - starts[j]).total_seconds() / (minutes * 60), 1e-3))
        return done, 1.0

    def atr15(self, p):
        if self.atr_k != self.k15:
            self.atr_k, self.atr_v = self.k15, atr(self.b15[max(0, self.k15 - 15):self.k15], p["atr_period"])
        return self.atr_v

    def trend(self):
        if self.k1h < 50:
            return None
        return self.c1h[self.k1h - 1] > self.ema1h[self.k1h - 1]

    def long_trend(self):
        if self.k1h < 200:
            return None
        return self.c1h[self.k1h - 1] > self.ema200[self.k1h - 1]

    def window(self, now):
        """Recent 15-min candles; adds the forming one if `now` is mid-candle. Returns (candles, frac)."""
        done = self.b15[max(0, self.k15 - 60):self.k15]
        bucket = now.replace(minute=now.minute - now.minute % 15, second=0, microsecond=0)
        if bucket == now:
            return done, 1.0
        part, j = None, self.i5 - 1
        while j >= 0 and self.t5[j] >= bucket:
            b = self.b5[j]
            part = dict(b) if part is None else {"t": b["t"], "o": b["o"], "h": max(part["h"], b["h"]),
                                                 "l": min(part["l"], b["l"]), "c": part["c"], "v": part["v"] + b["v"]}
            j -= 1
        if part is None:
            return done, 1.0
        part["t"] = iso(bucket)
        return done + [part], (now - bucket) / timedelta(minutes=15)


def run_backtest(bars5, base_p, variants=None, warmup_days=WARMUP_DAYS, progress=None, timeline=None, candle=STEP, raw=False,
                 states=None):
    """candle: candle size of bars5 (5 minutes normally; the 2-year check uses 15-minute candles). raw: also score
    every signal without the account rules (bot/lab/rawsignals.py; the daily job turns it on)."""
    variants = active() if variants is None else variants
    coins = {s: Coin(b, candle) for s, b in bars5.items() if b}
    if not coins:
        raise ValueError("no price history")
    first = min(c.t5[0] for c in coins.values())
    last = max(c.t5[-1] for c in coins.values()) + candle
    first = first.replace(minute=first.minute - first.minute % 15, second=0, microsecond=0) + timedelta(minutes=15)
    trade_from = first + timedelta(days=warmup_days)
    tested = [v for v in variants if v["check_every"] in (5, 15)]
    books = {v["id"]: fresh_book(params_for(v, base_p)) for v in tested}
    pars = {v["id"]: params_for(v, base_p) for v in tested}
    trades = {v["id"]: [] for v in tested}
    curve = {v["id"]: [] for v in tested}
    pend = {v["id"]: {} for v in tested}          # waiting limit buys
    raws = {v["id"]: [] for v in tested} if raw else {}
    btc = coins.get("BTC/USD")
    if states is None and btc:                     # the market's state each day (bot/lab/regime.py), if history allows
        from bot.lab import regime
        states = regime.daily(btc.b15)
    hours, btc_hourly = [], []                     # for the big-firm scorecard (daily returns, Bitcoin comparison)

    now, steps = first, 0
    while now <= last:
        new = {s: c.advance(now) for s, c in coins.items()}
        if now >= trade_from:
            on15 = now.minute % 15 == 0
            look_any = {v["id"]: (on15 if v["check_every"] == 15 else True) for v in tested}
            btc_4h = None
            if btc and btc.k15 >= 17:
                btc_4h = btc.b15[btc.k15 - 1]["c"] / btc.b15[btc.k15 - 17]["c"] - 1
            btc_trend = btc.long_trend() if btc else None
            market = {}
            for s, c in coins.items():
                px = c.last_close()
                if px is None:
                    continue
                market[s] = {"bid": px, "ask": px, "atr": c.atr15(base_p), "trend": c.trend(),
                             "base": [new[s]] if new[s] else [], "b15": None, "frac": 1.0, "_c": c,
                             "ctx": timeline.ctx(s, now) if timeline else None,
                             "mkt_state": (states or {}).get(now.strftime("%Y-%m-%d"))}
            win_cache = {}
            if on15 and now.minute == 0:
                hours.append(now)
                btc_hourly.append((market.get("BTC/USD") or {}).get("bid"))
            for v in tested:
                vid, p = v["id"], pars[v["id"]]
                look = look_any[vid]
                if look:
                    for s, m in market.items():
                        if s not in win_cache:
                            win_cache[s] = m["_c"].window(now) if not on15 else (m["_c"].b15[max(0, m["_c"].k15 - 60):m["_c"].k15], 1.0)
                        m["b15"], m["frac"] = win_cache[s]
                trades[vid] += step(books[vid], v, p, now, market, btc_4h, look, btc_trend, pend[vid], raws.get(vid))
                if on15 and now.minute == 0:
                    prices = {s: m["bid"] for s, m in market.items()}
                    curve[vid].append(books[vid].equity(prices))
        now += candle
        steps += 1
        if progress and steps % 2000 == 0:
            progress(now)

    days = max((last - trade_from).total_seconds() / 86400, 1e-9)
    cut = last - timedelta(days=CHECK_DAYS)          # entries/exits: learn before, check after (same as the daily job)
    results = []
    for v in tested:
        vid = v["id"]
        cash0 = pars[vid]["start_cash"]                # lab strategies $10,000, A the contest's $500
        st = stats(trades[vid], curve[vid], cash0, days)
        c = curve[vid]
        if len(c) >= 4:
            mid = c[len(c) // 2]
            st["first_half_pct"] = round((mid / cash0 - 1) * 100, 2)
            st["second_half_pct"] = round((c[-1] / mid - 1) * 100, 2)
            mid_t = trade_from + (last - trade_from) / 2      # closed trades per half: a half with almost none was sat out
            closes = [parse(t["ts"]) for t in trades[vid] if t["side"] in ("sell", "cover")]
            st["first_half_closed"] = sum(1 for t in closes if t < mid_t)
            st["second_half_closed"] = len(closes) - st["first_half_closed"]
        judged = [judge_exit(t, coins[t["symbol"]].after(parse(t["ts"])), last)          # shorts' buy-backs too
                  for t in trades[vid] if t["side"] in ("sell", "cover") and t["symbol"] in coins]
        st["exits"] = afterexit.summarize(judged)
        st["stress"] = stress_test(trades[vid], pars[vid]["position_pct"])
        st["entries"] = entrycheck.summarize([
            entrycheck.judge(t, coins[t["symbol"]].around(parse(t["ts"]), entrycheck.BEFORE, entrycheck.AFTER), last)
            for t in trades[vid] if t["side"] == "buy" and t["symbol"] in coins])
        pc = lambda sym, pv=pars[vid]: (lambda q: q["fee"] + q["slippage"])(venue.params(pv, sym))
        judged_e = [exitlab.judge(t, *coins[t["symbol"]].around(parse(t["ts"]), timedelta(0), exitlab.WINDOW, times=True), cost=pc(t["symbol"]))
                    for t in trades[vid] if t["side"] in ("buy", "short") and t["symbol"] in coins]
        actual = [(parse(t["ts"]) - timedelta(hours=float(t.get("held_hours") or 0)), t["pnl_pct"])
                  for t in trades[vid] if t["side"] in ("sell", "cover") and t.get("pnl_pct") is not None]
        st["entry_exit"] = exitlab.summarize(judged_e, actual, cut)
        if raw:
            st["raw"] = rawsignals.summarize(rawsignals.run(raws[vid], coins, pars[vid], candle), [r for _, r in actual],
                                             st["return_pct"], cut)
        st["check"] = check_stats(trades[vid], cut)          # trades opened on the last 30 days (unseen by learning)
        sells = [t for t in trades[vid] if t["side"] in ("sell", "cover") and t["symbol"] in coins]
        st["review"] = review.summarize([review.one(t) for t in sells], [
            review.hours_to_peak(t, *coins[t["symbol"]].around(parse(t["ts"]) - timedelta(hours=float(t.get("held_hours") or 0)),
                                                               timedelta(0), timedelta(hours=float(t.get("held_hours") or 0)), times=True))
            for t in sells])
        st["score"] = scorecard.one(curve[vid], hours, btc_hourly if all(btc_hourly) else None,
                                    [t.get("pnl_pct") for t in trades[vid] if t["side"] in ("sell", "cover")], cash0)
        results.append({"id": vid, "name": v["name"], "check_every": v["check_every"], "about": v.get("about", ""), **st})
    results.sort(key=lambda r: -r["value"])
    scorecard.deflate([r["score"] for r in results])
    if raw:
        rawsignals.mark(results)
    return {"from": iso(trade_from), "to": iso(last), "days": round(days, 1), "coins": len(coins),
            "results": results, "trades": trades}


_SHARED = {}


def _shard(i, n):
    sh = _SHARED
    part = sh["variants"][i::n]
    if not part:
        return None
    return run_backtest(sh["bars5"], sh["base_p"], variants=part, timeline=sh["timeline"], candle=sh["candle"],
                        warmup_days=sh["warmup_days"], progress=sh["progress"] if i == 0 else None, raw=sh["raw"],
                        states=sh["states"])


def run_parallel(bars5, base_p, variants, workers=None, timeline=None, candle=STEP, warmup_days=WARMUP_DAYS, progress=None,
                 raw=False, states=None):
    """run_backtest split across the computer's processors (GitHub's runners have 4). Every strategy is tested on its
    own book, so splitting them changes nothing in the results, only the time."""
    import multiprocessing as mp
    import os
    workers = workers or min(4, os.cpu_count() or 1)
    if workers <= 1 or len(variants) < 2 * workers:
        return run_backtest(bars5, base_p, variants=variants, timeline=timeline, candle=candle, warmup_days=warmup_days,
                            progress=progress, raw=raw, states=states)
    _SHARED.update(bars5=bars5, base_p=base_p, variants=variants, timeline=timeline, candle=candle,
                   warmup_days=warmup_days, progress=progress, raw=raw, states=states)
    with mp.get_context("fork").Pool(workers) as pool:
        parts = [r for r in pool.starmap(_shard, [(i, workers) for i in range(workers)]) if r]
    _SHARED.clear()
    out = dict(parts[0])
    out["results"] = sorted((r for pt in parts for r in pt["results"]), key=lambda r: -r["value"])
    out["trades"] = {k: v for pt in parts for k, v in pt["trades"].items()}
    scorecard.deflate([r["score"] for r in out["results"] if "score" in r])   # luck correction over ALL strategies, not one shard
    if raw:
        rawsignals.mark(out["results"])                                        # vs the random control, across shards
    return out


def _stress_cell(s):
    return f"{s['chance_profit_pct']}% ({s['bad_case_pct']:+.0f}%)" if s else "—"


def review_section(results, top=20):
    rows = [r for r in results if (r.get("review") or {}).get("reviewed", 0) >= 15]
    if not rows:
        return []
    pc = lambda v: "—" if v is None else f"{v}%"
    out = ["## Every sale reviewed: best and worst price while holding", "",
           "Best while held = the average best price reached while the trade was open; kept = the move captured at the "
           "exit (before costs). Sold too late = it was up one risk unit or more but gave back more than half of that. "
           "Loser was up = a losing trade had been up one risk unit. Winner dipped = a winning trade first fell 0.75 risk "
           "units (stop nearly hit: bought early or stop too tight). Selling too early, buying too late or too early: see "
           "the columns of the main table.", "",
           "| Strategy | Trades | Best while held | Kept | Kept of best | Sold too late | Loser was up first | Winner dipped first | Hours to best (median) |",
           "|---|---|---|---|---|---|---|---|---|"]
    rows.sort(key=lambda r: -r["value"])
    for r in rows[:top] + [r for r in rows[top:] if r["id"] in ("A", "Y", "Z")]:
        v = r["review"]
        out.append(f"| {r['id']}. {r['name'][:60]} | {v['reviewed']} | {v['avg_peak_pct']:+.2f}% | {v['avg_kept_pct']:+.2f}% | "
                   f"{pc(v['kept_of_peak_pct'])} | {pc(v['sold_too_late_pct'])} | {pc(v['loser_was_up_pct'])} | "
                   f"{pc(v['winner_dipped_pct'])} | {'—' if v['median_hours_to_peak'] is None else v['median_hours_to_peak']} |")
    return out + [""]


def _best_at(e, k):
    """Check-day result of the exit that did best on the learn days among those with stop width k."""
    names = [n for n, r in exitlab.MENU if r.get("stop_x", 1.0) == k and e["menu"].get(n, {}).get("learn") is not None]
    if not names:
        return None
    return e["menu"][max(names, key=lambda n: e["menu"][n]["learn"])]["check"]


def entry_exit_section(results, top=20):
    """Entries and exits judged separately (bot/lab/exitlab.py)."""
    rows = [r for r in results if (r.get("entry_exit") or {}).get("entries", 0) >= 20]
    if not rows:
        return []
    ctrl = [r["entry_exit"]["up_first_pct"] for r in rows if r["id"] in ("Y", "Z") and r["entry_exit"].get("up_first_pct") is not None]
    base = round(sum(ctrl) / len(ctrl), 1) if ctrl else None
    pc = lambda v: "—" if v is None else f"{v:+.2f}%"
    out = ["## Entries and exits, judged separately", "",
           "Entry quality: how often the price went one risk unit up before one down (24 h) after the entry, whatever the "
           "exit did" + (f". Random entries (Y, Z) manage {base}%: an entry needs clearly more to have an edge." if base else "."),
           "",
           "Exit menu: every entry replayed with each exit on the prices that followed (same stop, fees, slippage): "
           "targets at 1-3x the risk, or holding 1-24 h. Average result per trade on the learn days (first 60) and the "
           "unseen check days (last 30). An exit only counts if it also wins on the check days.", "",
           "Stop widths: the best exit with the strategy's own stop, 1.5x and 2x as wide, each picked on the learn days and "
           "shown on the check days (Grok's lab says stops are too tight; this checks it on our data).", "",
           "Before fees: the average move in the trade's direction 24 h after the entry, with no stop and no costs "
           "(learn / check days). Random entries show what no skill looks like; clearly below them means the strategy "
           "picks the wrong side (the daily job then tries it flipped); near them means it only loses to costs.", "",
           "| Strategy | Entries | Went up 1R first | Before fees, 24 h (learn / check) | Its own exits (learn / check) | Best menu exit (on learn days) | That exit (learn / check) | Hold 4 h (check) | Stop x1 / x1.5 / x2 (check) |",
           "|---|---|---|---|---|---|---|---|---|"]
    rows.sort(key=lambda r: -(r["entry_exit"].get("up_first_pct") or 0))
    for r in rows[:top] + [r for r in rows[top:] if r["id"] in ("A", "Y", "Z")]:
        e = r["entry_exit"]
        b = e.get("best_learn")
        m = e["menu"].get(b, {}) if b else {}
        g = (e.get("gross") or {}).get("24h") or {}
        out.append(f"| {r['id']}. {r['name'][:60]} | {e['entries']} | {e.get('up_first_pct')}% | "
                   f"{pc(g.get('learn'))} / {pc(g.get('check'))} | "
                   f"{pc(e['actual']['learn'])} / {pc(e['actual']['check'])} | {b or '—'} | {pc(m.get('learn'))} / {pc(m.get('check'))} | "
                   f"{pc(e['menu']['hold 4h']['check'])} | {' / '.join(pc(_best_at(e, k)) for k in (1.0, 1.5, 2.0))} |")
    return out + [""]


def write_report(out, folder):
    folder.mkdir(parents=True, exist_ok=True)
    slim = {k: v for k, v in out.items() if k not in ("trades", "sessions")}
    (folder / "results.json").write_text(json.dumps(slim, indent=1))
    if out.get("sessions"):
        (folder / "sessions.json").write_text(json.dumps({"cut": out.get("sessions_cut"), "by_strategy": out["sessions"]}))
    rows = []
    for vid, ts in out["trades"].items():
        rows += [{"strategy": vid, **{k: t.get(k) for k in ("ts", "symbol", "side", "price", "dollars", "pnl", "reason", "held_hours", "mfe", "mae")}} for t in ts]
    (folder / "trades.json").write_text(json.dumps(rows))
    fmt = lambda v, suf="": "—" if v is None else f"{v}{suf}"
    lines = [
        "# Strategy lab: past-price test", "",
        f"Replayed {out['days']} days of real Coinbase prices ({out['from'][:10]} to {out['to'][:10]}) on {out['coins']} coins. "
        "Every lab strategy started with $10,000 of play money like a Coinbase futures account (whole contracts, Coinbase "
        "fees, slippage and funding); A, the contest rules, with the contest's $500. Returns are in percent.", "",
        "| Rank | Strategy | Looks every | End value | Return | Closed trades | Per day | Win rate | Profit factor | Worst drop | 1st half | 2nd half | Sold too early | Good exits | Buy timing good / late / could wait | Stress test: chance of profit (bad case) | Status |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    if out.get("tested_new"):
        lines.insert(3, f"Also tested {out['tested_new']} brand-new strategy ideas today; the 10 best are listed as \"new idea\".\n")
    for i, r in enumerate(out["results"], 1):
        lines.append(f"| {i} | {r['id']}. {r['name']} | {r['check_every']} min | ${r['value']:.2f} | {r['return_pct']:+.1f}% | "
                     f"{r['closed']} | {fmt(r['trades_per_day'])} | {fmt(r['win_rate'], '%')} | {fmt(r['profit_factor'])} | "
                     f"{r['max_drawdown_pct']:.1f}% | {fmt(r.get('first_half_pct'), '%')} | {fmt(r.get('second_half_pct'), '%')} | {fmt((r.get('exits') or {}).get('too_early_pct'), '%')} | {fmt((r.get('exits') or {}).get('good_pct'), '%')} | {fmt((r.get('entries') or {}).get('good_pct'), '%')} / {fmt((r.get('entries') or {}).get('late_pct'), '%')} / {fmt((r.get('entries') or {}).get('wait_pct'), '%')} | {_stress_cell(r.get('stress'))} | {r.get('status', 'active')} |")
    lines += ["", "Sold too early / good exits: after each sale the price was watched for 24 hours. Too early = it rose one "
              "risk unit (the trade's first stop distance) before falling one; good exit = it fell first (holding would have lost "
              "or been stopped out anyway). The rest were about right.", "",
              "Buy timing: in the 4 hours after each buy, good = the price rose half a risk unit before falling half a unit; "
              "late = it fell first after the coin had already run up a full unit in the hour before (chasing); could wait = "
              "it fell first without that run-up (a cheaper price came soon after).", "",
              "Stress test: the strategy's own trades redrawn at random 1,000 times and replayed with its bet size: the "
              "chance it ends in profit, and in brackets the bad case (worst 5% of outcomes).", "",
              "Profit factor = money won / money lost (above 1 makes money). A strategy that only wins in one half "
              "probably got lucky. Past results are a filter, not a promise: winners still have to prove themselves in the live lab.", ""]
    lines += rawsignals.section(out["results"])
    lines += entry_exit_section(out["results"])
    lines += review_section(out["results"])
    lines += scorecard.section(out["results"])
    if out.get("sweeps"):
        lines += ["## Settings sweep", "",
                  "The best strategies, each with one setting changed at a time (entry trigger lower/higher, stop tighter/wider, "
                  "time limit halved/doubled). Robust = at least 60% of the changed versions still make money; only then may a "
                  "changed version join the lab. A setting that only works on its own is usually luck.", "",
                  "| Strategy | Its return | Changed versions making money | Robust | Best change |", "|---|---|---|---|---|"]
        for sw in out["sweeps"]:
            best = max(sw["neighbors"], key=lambda n: n["return_pct"])
            lines.append(f"| {sw['parent']} | {sw['parent_return']:+.1f}% | {sw['share_good']}% of {len(sw['neighbors'])} | "
                         f"{'yes' if sw['robust'] else 'no'} | {best['change']}: {best['return_pct']:+.1f}% |")
        lines.append("")
    if out.get("hour_tests"):
        from bot.lab.sessions import describe
        lines += ["## Trading-hours and market-mood tests", "",
                  "Hours picked on the first 60 days; kept only if they beat trading all day on the last 30 (unseen).", "",
                  "| Version | Of | Hours | Last 30 days: this / all day | Kept |", "|---|---|---|---|---|"]
        for h in out["hour_tests"]:
            what = describe(h["hours"]) if h.get("hours") else ("market: " + " or ".join(h.get("moods") or []))
            lines.append(f"| {h['id']} | {h['parent']} | {what} | ${h['check_pnl']:+.2f} / ${h['parent_check_pnl']:+.2f} | "
                         f"{'yes' if h['kept'] else 'no'} |")
        lines.append("")
    (folder / "README.md").write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=90)
    a = ap.parse_args()
    base_p = json.loads((ROOT / "config" / "params.json").read_text())
    symbols = json.loads((ROOT / "state" / "universe.json").read_text())["symbols"]
    end = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    end -= timedelta(minutes=end.minute % 5)
    start = end - timedelta(days=a.days + WARMUP_DAYS)
    print(f"fetching {len(symbols)} coins, {a.days + WARMUP_DAYS} days of 5-min candles", flush=True)
    bars5 = fetch_history(market_data(), symbols, start, end)
    print(f"got {sum(len(v) for v in bars5.values())} candles for {len(bars5)} coins; replaying", flush=True)
    out = run_backtest(bars5, base_p, progress=lambda t: print("  at", iso(t), flush=True))
    write_report(out, ROOT / "lab" / "backtest")
    for r in out["results"]:
        print(f"{r['id']} {r['name']:<34} ${r['value']:>8.2f} {r['return_pct']:+6.1f}%  trades {r['closed']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
