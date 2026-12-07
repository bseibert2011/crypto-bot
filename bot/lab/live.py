"""Live strategy lab: every strategy in variants.py trades its own $500 of play money on live Alpaca prices.

Runs as its own service on the server (claude-crypto-bot-lab), separate from the contest bot, so a problem here
can never touch the contest bot's trades. It never trades real money and never changes the contest bot.

- Every minute (20 s after the minute, once Alpaca has published it): new 1-minute candles and prices; each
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

from bot.data import AlpacaData
from bot.indicators import atr, ema
from bot.lab.engine import aggregate, iso, parse, split_forming, stats, step
from bot.lab.variants import VARIANTS, params_for
from bot.ledger import Ledger

ROOT = Path(__file__).resolve().parent.parent.parent
DIR = ROOT / "lab" / "live"
LOOP_S = 10
MINUTE_DELAY_S = 20
CURVE_MAX = 3000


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
        return json.loads((ROOT / "state" / "universe.json").read_text())["symbols"]
    except (OSError, ValueError, KeyError):
        return ["BTC/USD", "ETH/USD", "SOL/USD", "DOGE/USD", "PEPE/USD"]


class Lab:
    def __init__(self, folder=DIR):
        self.dir = folder
        self.dir.mkdir(parents=True, exist_ok=True)
        try:
            d = json.loads((self.dir / "books.json").read_text())
        except (OSError, ValueError):
            d = {"started": iso(datetime.now(timezone.utc)), "books": {}, "curve": {}}
        self.started = d["started"]
        self.books = {vid: Ledger(b) for vid, b in d["books"].items()}
        self.curve = d.get("curve", {})
        base = base_params()
        for v in VARIANTS:
            self.books.setdefault(v["id"], Ledger.fresh(params_for(v, base)))
            self.curve.setdefault(v["id"], [])

    # ---------- files
    def save(self, new_trades):
        write_atomic(self.dir / "books.json", json.dumps(
            {"started": self.started, "books": {k: b.to_dict() for k, b in self.books.items()}, "curve": self.curve}))
        if new_trades:
            path, rows = self.dir / "trades.csv", []
            fields = ["strategy", "ts", "symbol", "side", "price", "qty", "dollars", "stop", "pnl", "pnl_pct",
                      "reason", "held_hours", "mfe", "mae", "score"]
            if path.exists():
                with path.open() as f:
                    rows = list(csv.DictReader(f))
            rows += [{k: (t.get(k) if k != "score" else (t.get("score"))) for k in fields} for t in new_trades]
            tmp = path.with_suffix(".csv.tmp")
            with tmp.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
                w.writeheader()
                w.writerows(rows)
            os.replace(tmp, path)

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

    def summary(self, prices, now):
        base, trades = base_params(), self.all_trades()
        days = max((now - parse(self.started)).total_seconds() / 86400, 1 / 1440)
        out = []
        for v in VARIANTS:
            vid, led = v["id"], self.books[v["id"]]
            mine = [t for t in trades if t["strategy"] == vid]
            pts = [e for _, e in self.curve[vid]] + [led.equity(prices)]
            st = stats([{"side": t["side"], "pnl": t["pnl"] or 0} for t in mine], pts, base["start_cash"], days)
            out.append({"id": vid, "name": v["name"], "check_every": v["check_every"], "about": v["about"], **st,
                        "open": [{"symbol": s, "entry": p["entry"], "stop": p["stop"],
                                  "pnl_pct": (prices.get(s, p["entry"]) * p["qty"]) / p["cost"] - 1}
                                 for s, p in led.positions.items()]})
        out.sort(key=lambda r: -r["value"])
        return {"started": self.started, "updated": iso(now), "days": round(days, 2), "results": out}

    # ---------- trading
    def stop_check(self, data, now):
        """Between minutes: sell any lab trade whose live price is at or below its stop."""
        syms = sorted({s for b in self.books.values() for s in b.positions})
        if not syms:
            return []
        quotes, base, done = data.latest_quotes(syms), base_params(), []
        for v in VARIANTS:
            led, p = self.books[v["id"]], params_for(v, base)
            for s, pos in list(led.positions.items()):
                q = quotes.get(s) or {}
                if q.get("ap") and q.get("bp") and (q["ap"] + q["bp"]) / 2 <= pos["stop"]:
                    t = led.sell(s, q["bp"], "trail" if pos["trailing"] else "stop", now, p)
                    done.append({"strategy": v["id"], **t})
        return done

    def minute(self, data, now, cache):
        """now: the start of the current minute (UTC). Returns (trades, prices)."""
        syms = sorted(set(universe()) | {s for b in self.books.values() for s in b.positions})
        if not cache.get("b15_at") or now - cache["b15_at"] >= timedelta(minutes=15) or now.minute % 15 == 0:
            cache["b15"] = data.bars(syms, "15Min", now - timedelta(days=2), now)
            cache["b1h"] = data.bars(syms, "1Hour", now - timedelta(days=4), now)
            cache["b15_at"] = now
        b1 = data.bars(syms, "1Min", now - timedelta(minutes=40), now)
        quotes = data.latest_quotes(syms)
        market = {}
        for s in syms:
            q = quotes.get(s) or {}
            done15 = list(cache["b15"].get(s) or [])
            later = [b for b in (b1.get(s) or []) if not done15 or b["t"] >= iso(parse(done15[-1]["t"]) + timedelta(minutes=15))]
            fin, forming, frac = split_forming(aggregate(later, 15), 15, now)
            done15 += fin
            closes1h = [b["c"] for b in cache["b1h"].get(s) or []]
            market[s] = {"bid": q.get("bp"), "ask": q.get("ap"), "atr": atr(done15[-15:], base_params()["atr_period"]),
                         "trend": (closes1h[-1] > ema(closes1h, 50)) if len(closes1h) >= 50 else None,
                         "base": (b1.get(s) or [])[-40:], "_done": done15, "_forming": forming, "_frac": frac}
        btc = market.get("BTC/USD", {}).get("_done") or []
        btc_4h = btc[-1]["c"] / btc[-17]["c"] - 1 if len(btc) >= 17 else None
        base, trades = base_params(), []
        for v in VARIANTS:
            look = now.minute % v["check_every"] == 0
            for m in market.values():
                if v["check_every"] == 15 or m["_forming"] is None:
                    m["b15"], m["frac"] = m["_done"][-60:], 1.0
                else:
                    m["b15"], m["frac"] = m["_done"][-59:] + [m["_forming"]], m["_frac"]
            for t in step(self.books[v["id"]], v, params_for(v, base), now, market, btc_4h, look):
                trades.append({"strategy": v["id"], **t})
        prices = {s: (m["bid"] + m["ask"]) / 2 for s, m in market.items() if m["bid"] and m["ask"]}
        if now.minute == 0:
            for v in VARIANTS:
                self.curve[v["id"]] = (self.curve[v["id"]] + [[iso(now), round(self.books[v["id"]].equity(prices), 4)]])[-CURVE_MAX:]
        return trades, prices


def main():
    data, lab, cache, last_minute, prices = AlpacaData(), Lab(), {}, None, {}
    log("strategy lab started: " + ", ".join(v["id"] for v in VARIANTS))
    while True:
        now = datetime.now(timezone.utc)
        minute = now.replace(second=0, microsecond=0)
        try:
            if minute != last_minute and now.second >= MINUTE_DELAY_S:
                last_minute = minute
                trades, prices = lab.minute(data, minute, cache)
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
        time.sleep(LOOP_S)


if __name__ == "__main__":
    sys.exit(main())
