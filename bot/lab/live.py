"""Live strategy lab: every active strategy in lab/strategies.json trades its own play money ($10,000 lab, $500 for A) on live
Alpaca prices.

Runs as its own service on the server (claude-crypto-bot-lab), separate from the contest bot, so a problem here
can never touch the contest bot's trades. It never trades real money and never changes the contest bot.

- Every minute (20 s after the minute, once Alpaca has published it): reloads lab/strategies.json (new strategies
  get a fresh $500, retired ones stop and keep their final score), gets new 1-minute candles and prices; each
  strategy manages its open trades and, if it is one of its times to look, looks for buys.
- Every 10 seconds in between: stop check on the lab's open trades at the live price (sells at the bid).
- Files: lab/live/ on the server only (books.json, trades.csv, summary.json). The contest bot's runner copies
  summary and trades into lab/live-summary.json and lab/live-trades.csv when it saves to GitHub.
"""
import csv
import json
import os
import sys
import time
import traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot import afterexit, entrycheck
from bot import data as market
from bot.data import market_data
from bot.smartmoney import Collector
from bot.indicators import atr, ema
from bot.lab import venue
from bot.lab import variants as V
from bot.lab.engine import aggregate, iso, parse, split_forming, stats, step
from bot.lab.shorts import LabLedger as Ledger
from bot.selfupdate import Watcher

ROOT = Path(__file__).resolve().parent.parent.parent
DIR = ROOT / "lab" / "live"
LOOP_S = 10
MINUTE_DELAY_S = 20
CURVE_MAX = 3000
FIELDS = ["strategy", "ts", "symbol", "side", "price", "qty", "dollars", "stop", "pnl", "pnl_pct",
          "reason", "held_hours", "mfe", "mae", "score", "entry", "first_stop", "order", "waited_min"]


def log(msg):
    print(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S}Z {msg}", flush=True)


def write_atomic(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def base_params():
    return json.loads((ROOT / "config" / "params.json").read_text())


def universe():
    try:
        return venue.lab_symbols(json.loads((ROOT / "state" / "universe.json").read_text())["symbols"])
    except (OSError, ValueError, KeyError):
        return ["BTC/USD", "ETH/USD", "SOL/USD", "DOGE/USD", "PEPE/USD"]


class Lab:
    def __init__(self, folder=DIR, strategies_path=V.PATH):
        self.dir, self.spath = folder, strategies_path
        self.dir.mkdir(parents=True, exist_ok=True)
        try:
            d = json.loads((self.dir / "books.json").read_text())
        except (OSError, ValueError):
            d = {}
        if d and d.get("data", "alpaca") != market.SOURCE:
            self._archive(d.get("data", "alpaca"))   # results on another price source don't mix with these
            d = {}
        acct = V.load(self.spath).get("house", {}).get("start_cash", 500.0)
        if d and d.get("account", 500.0) != acct:   # lab account size changed (2026-12-09: $500 -> $10,000)
            self._archive(f"account{int(d.get('account', 500.0))}", why=f"lab account changed to ${acct:,.0f}")
            d = {}
        self.account = acct
        self.started = d.get("started") or iso(datetime.now(timezone.utc))
        self.books = {vid: Ledger(b) for vid, b in d.get("books", {}).items()}
        self.curve = d.get("curve", {})
        self.joined = d.get("joined", {})          # when each strategy got its account here
        self.retired = d.get("retired", {})        # id -> final report card
        self.pending = d.get("pending", {})        # id -> waiting limit buys
        self.strategies = [x for x in d.get("strategies", []) if x.get("id") in self.books]   # last good list
        self.smart = None                           # top-trader collector (set by main on the server)
        self.context = None                         # market context collector (set by main on the server)
        self.reload(datetime.now(timezone.utc), {})

    def _archive(self, old, why=None):
        dest = self.dir / f"archive-{old}-{datetime.now(timezone.utc):%Y%m%d%H%M}"
        dest.mkdir(parents=True, exist_ok=True)
        for name in ("books.json", "trades.csv", "after_exit.csv", "entry_check.csv", "summary.json"):
            if (self.dir / name).exists():
                os.replace(self.dir / name, dest / name)
        log(f"{why or f'price source changed from {old} to {market.SOURCE}'}: old lab books moved to {dest.name}, fresh start")

    def reload(self, now, prices):
        """Follow lab/strategies.json: fresh books for new strategies, final scores for retired ones."""
        want = V.active(self.spath)
        if not want:
            return                                  # missing or half-written file: never retire everything
        base, ids = base_params(), {s["id"] for s in want}
        for s in want:
            if s["id"] not in self.books:
                self.books[s["id"]] = Ledger.fresh(V.params_for(s, base))
                self.curve[s["id"]] = []
                self.joined[s["id"]] = iso(now)
                self.retired.pop(s["id"], None)
        for vid in [v for v in self.books if v not in ids]:
            known = self.strategies + V.load(self.spath).get("strategies", [])
            old = next((s for s in known if s["id"] == vid), {"id": vid, "name": vid})
            card = self._card(old, prices, now)
            card["retired_at"] = iso(now)
            self.retired[vid] = {**card, "open": []}
            self.books.pop(vid)
            self.curve.pop(vid, None)
            self.pending.pop(vid, None)
        self.strategies = want

    # ---------- files
    def save(self, new_trades):
        write_atomic(self.dir / "books.json", json.dumps(
            {"started": self.started, "account": self.account, "books": {k: b.to_dict() for k, b in self.books.items()},
             "curve": self.curve, "joined": self.joined, "retired": self.retired, "strategies": self.strategies,
             "data": market.SOURCE, "pending": self.pending}))
        if new_trades:
            path = self.dir / "trades.csv"
            new = not path.exists()
            if not new:
                with path.open() as f:
                    header = f.readline().strip().split(",")
                if header != FIELDS:            # older file: rewrite it with the current columns first
                    old = self.all_trades()
                    with path.open("w", newline="") as f:
                        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
                        w.writeheader()
                        w.writerows(old)
            with path.open("a", newline="") as f:
                w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
                if new:
                    w.writeheader()
                w.writerows(new_trades)

    def all_trades(self):
        try:
            with (self.dir / "trades.csv").open() as f:
                rows = list(csv.DictReader(f))
        except OSError:
            return []
        for r in rows:
            for k in ("pnl", "price", "dollars"):
                r[k] = float(r[k]) if r.get(k) not in ("", None) else None
        return rows

    def _card(self, s, prices, now, trades=None):
        vid, led = s["id"], self.books[s["id"]]
        trades = self.all_trades() if trades is None else trades
        mine = [t for t in trades if t["strategy"] == vid and t["ts"] >= self.joined.get(vid, "")]
        since = parse(self.joined.get(vid, self.started))
        days = max((now - since).total_seconds() / 86400, 1 / 1440)
        pts = [e for _, e in self.curve.get(vid, [])] + [led.equity(prices)]
        st = stats([{"side": t["side"], "pnl": t["pnl"] or 0} for t in mine], pts, V.params_for(s, base_params())["start_cash"], days)
        return {"id": vid, "name": s.get("name", vid), "check_every": s.get("check_every"), "about": s.get("about", ""),
                "family": s.get("family"), "origin": s.get("origin", "claude"), "added": s.get("added"),
                "joined": self.joined.get(vid), "days": round(days, 2), **st,
                "side": (s.get("set") or {}).get("side", "long"),
                "open": [{"symbol": sym, "entry": p["entry"], "stop": p["stop"], "qty": p["qty"], "cost": p["cost"],
                          "opened": p["opened"], "trailing": p["trailing"], "side": p.get("side", "long"),
                          "pnl_pct": led.open_pnl_pct(sym, prices.get(sym, p["entry"]))}
                         for sym, p in led.positions.items()],
                "waiting": [{"symbol": sym, "limit": o["limit"], "expires": o["expires"]}
                            for sym, o in self.pending.get(vid, {}).items()]}

    def summary(self, prices, now):
        trades = self.all_trades()
        days = max((now - parse(self.started)).total_seconds() / 86400, 1 / 1440)
        out = sorted((self._card(s, prices, now, trades) for s in self.strategies), key=lambda r: -r["value"])
        return {"started": self.started, "updated": iso(now), "days": round(days, 2), "results": out,
                "retired": sorted(self.retired.values(), key=lambda r: r.get("retired_at", ""), reverse=True)}

    # ---------- trading
    def stop_check(self, data, now):
        """Between minutes: sell any lab trade whose live price is at or below its stop."""
        syms = sorted({s for b in self.books.values() for s in b.positions})
        if not syms:
            return []
        quotes, base, done = data.latest_quotes(syms), base_params(), []
        for v in self.strategies:
            led, p = self.books[v["id"]], V.params_for(v, base)
            for s, pos in list(led.positions.items()):
                q = quotes.get(s) or {}
                if not (q.get("ap") and q.get("bp")):
                    continue
                mid = (q["ap"] + q["bp"]) / 2
                if pos.get("side") == "short":       # a short is stopped when the price rises to its stop
                    if mid >= pos["stop"]:
                        t = led.sell(s, q["ap"], "trail" if pos["trailing"] else "stop", now, venue.params(p, s, q["ap"], pos, now))
                        done.append({"strategy": v["id"], **t})
                elif mid <= pos["stop"]:
                    t = led.sell(s, q["bp"], "trail" if pos["trailing"] else "stop", now, venue.params(p, s, q["bp"], pos, now))
                    done.append({"strategy": v["id"], **t})
        return done

    def minute(self, data, now, cache):
        """now: the start of the current minute (UTC). Returns (trades, prices)."""
        self.reload(now, cache.get("prices", {}))
        syms = sorted(set(universe()) | {s for b in self.books.values() for s in b.positions})
        if not cache.get("b15_at") or now - cache["b15_at"] >= timedelta(minutes=15) or now.minute % 15 == 0:
            cache["b15"] = data.bars(syms, "15Min", now - timedelta(days=2), now)
            cache["b1h"] = data.bars(syms, "1Hour", now - timedelta(days=10), now)
            cache["b15_at"] = now
        if not cache.get("state_at") or now - cache["state_at"] >= timedelta(hours=1):
            try:                       # the market's state today (bull/bear/sideways, bot/lab/regime.py) for specialists
                from bot.lab import regime
                rows = data.bars(["BTC/USD"], "1Day", now - timedelta(days=240), now).get("BTC/USD") or []
                cache["state"] = regime.state_on(rows, now.strftime("%Y-%m-%d"))
            except Exception as e:
                print(f"lab: market state failed: {e}", flush=True)
            cache["state_at"] = now
        if (not cache.get("b1d_at") or now - cache["b1d_at"] >= timedelta(hours=1)) and any(
                v.get("set", {}).get("lvl_chart", 0) >= 1440 or v.get("set", {}).get("chart", 0) >= 1440 for v in self.strategies):
            try:                       # daily candles, only while a strategy draws its levels on the daily chart
                cache["b1d"] = data.bars(syms, "1Day", now - timedelta(days=100), now)
            except Exception as e:
                print(f"lab: daily candles failed: {e}", flush=True)
            cache["b1d_at"] = now
        b1 = data.bars(syms, "1Min", now - timedelta(minutes=40), now)
        quotes = data.latest_quotes(syms)
        base = base_params()
        market = {}
        for s in syms:
            q = quotes.get(s) or {}
            done15 = list(cache["b15"].get(s) or [])
            cut = iso(parse(done15[-1]["t"]) + timedelta(minutes=15)) if done15 else ""
            later = [b for b in (b1.get(s) or []) if b["t"] >= cut]
            fin, forming, frac = split_forming(aggregate(later, 15), 15, now)
            done15 += fin
            closes1h = [b["c"] for b in cache["b1h"].get(s) or []]
            market[s] = {"bid": q.get("bp"), "ask": q.get("ap"), "atr": atr(done15[-15:], base["atr_period"]),
                         "trend": (closes1h[-1] > ema(closes1h[-96:], 50)) if len(closes1h) >= 50 else None,
                         "base": (b1.get(s) or [])[-40:], "_done": done15, "_forming": forming, "_frac": frac,
                         "_1h": [b for b in cache["b1h"].get(s) or [] if not done15 or b["t"] < done15[-1]["t"][:14] + "00:00Z"],
                         "_1d": [b for b in (cache.get("b1d") or {}).get(s) or [] if b["t"][:10] < now.strftime("%Y-%m-%d")],
                         "mkt_state": cache.get("state"),
                         "_long": (closes1h[-1] > ema(closes1h, 200)) if len(closes1h) >= 200 else None}
        smart = self.smart.snapshot() if self.smart else []
        cut = iso(now - timedelta(hours=4)).replace("Z", "+00:00")
        by_sym = {}
        for e in smart:
            if e["ts"] >= cut:
                by_sym.setdefault(e["symbol"], []).append(e)
        tl = self.context.timeline() if self.context else None
        for s, m in market.items():
            m["smart"] = by_sym.get(s, [])
            m["ctx"] = tl.ctx(s, now) if tl else None
        btc = market.get("BTC/USD", {})
        b15btc = btc.get("_done") or []
        btc_4h = b15btc[-1]["c"] / b15btc[-17]["c"] - 1 if len(b15btc) >= 17 else None
        trades = []
        for v in self.strategies:
            look = now.minute % v["check_every"] == 0
            for m in market.values():
                if v["check_every"] == 15 or m["_forming"] is None:
                    m["b15"], m["frac"] = m["_done"][-60:], 1.0
                else:
                    m["b15"], m["frac"] = m["_done"][-59:] + [m["_forming"]], m["_frac"]
            pend = self.pending.setdefault(v["id"], {})
            for t in step(self.books[v["id"]], v, V.params_for(v, base), now, market, btc_4h, look, btc.get("_long"), pend):
                trades.append({"strategy": v["id"], **t})
        prices = {s: (m["bid"] + m["ask"]) / 2 for s, m in market.items() if m["bid"] and m["ask"]}
        cache["prices"] = prices
        if now.minute % 15 == 3:                # watch lab sales for 24h to learn which exits were good
            try:
                rows = self.all_trades()
                afterexit.update(self.dir / "after_exit.csv", rows, data, now)
                entrycheck.update(self.dir / "entry_check.csv", rows, data, now)
            except Exception:                   # noqa: BLE001 - never blocks the lab
                log("after-exit check failed:\n" + traceback.format_exc())
        if now.minute == 0:
            for v in self.strategies:
                self.curve[v["id"]] = (self.curve.get(v["id"], []) + [[iso(now), round(self.books[v["id"]].equity(prices), 4)]])[-CURVE_MAX:]
        return trades, prices


def main():
    data, lab, cache, last_minute, prices = market_data(), Lab(), {}, None, {}
    try:                                          # market context: funding, open interest, Fear & Greed, daily
        from bot.lab.context import Collector as ContextCollector
        lab.context = ContextCollector(lab.dir, universe, data, log=log).start()
    except Exception:                             # noqa: BLE001 - the lab runs without it
        log("context collector failed to start:\n" + traceback.format_exc())
    try:                                          # top traders' trades, collected in the background
        lab.smart = Collector(lab.dir, ROOT / "lab" / "smart" / "traders.json", log=log).start()
    except Exception:                             # noqa: BLE001 - the lab runs without it
        log("top-trader collector failed to start:\n" + traceback.format_exc())
    watcher = Watcher()
    log("strategy lab started: " + ", ".join(v["id"] for v in lab.strategies))
    while True:
        now = datetime.now(timezone.utc)
        minute = now.replace(second=0, microsecond=0)
        try:
            if minute != last_minute and now.second >= MINUTE_DELAY_S:
                last_minute = minute
                before = {s["id"] for s in lab.strategies}
                trades, prices = lab.minute(data, minute, cache)
                after = {s["id"] for s in lab.strategies}
                if before != after:
                    log(f"strategies changed: added {sorted(after - before)} retired {sorted(before - after)}")
                lab.save(trades)
                write_atomic(lab.dir / "summary.json", json.dumps(lab.summary(prices, now.replace(microsecond=0)), default=str))
                for t in trades:
                    log(f"{t['strategy']} {t['side']} {t['symbol']} " + (f"{t['pnl']:+.2f}" if t.get("pnl") is not None else f"${t['dollars']:.0f}"))
            else:
                sold = lab.stop_check(data, now.replace(microsecond=0))
                if sold:
                    lab.save(sold)
                    for t in sold:
                        log(f"{t['strategy']} stop {t['symbol']} {t['pnl']:+.2f}")
        except Exception:
            log("error:\n" + traceback.format_exc())
        if watcher.changed():
            log("new code arrived; restarting to use it")
            return 0
        time.sleep(LOOP_S)


if __name__ == "__main__":
    sys.exit(main())
