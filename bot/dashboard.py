"""Live, read-only dashboard served by the droplet: http://<droplet-ip>:8080

/            the page (dashboard/index.html)
/api/state   books, open trades with live prices, trade history, balance history, market view
/api/bars    price candles for one coin (?symbol=PEPE/USD&tf=1Min|5Min|15Min|1Hour)
/api/price   latest price for one coin (?symbol=PEPE/USD), polled every 2 seconds by the chart

It only reads the files the bot writes and Coinbase's free price data. It never trades or writes anything.
"""
import csv
import json
import os
import re
import sys
import threading
import time
import traceback
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from bot import run
from bot.data import TF_MINUTES, market_data
from bot.ledger import Ledger
from bot.selfupdate import Watcher

PAGE = Path(__file__).resolve().parent.parent / "dashboard" / "index.html"
SYMBOL_RE = re.compile(r"^[A-Z0-9]{1,12}/USD$")
HISTORY_DAYS = {"1Min": 0.25, "5Min": 1, "15Min": 3, "1Hour": 10}

_cache, _lock = {}, threading.Lock()


class BadRequest(Exception):
    pass


def cached(key, ttl, fn):
    now = time.monotonic()
    with _lock:
        hit = _cache.get(key)
        if hit and now - hit[0] < ttl:
            return hit[1]
    val = fn()
    with _lock:
        _cache[key] = (now, val)
    return val


def _num(v):
    if v in ("", None):
        return None
    try:
        return float(v)
    except ValueError:
        return v


def read_json(name, default):
    """The bot rewrites these files often; if one is caught half-written, serve the last good copy."""
    try:
        v = json.loads((run.ROOT / name).read_text())
        with _lock:
            _cache["file:" + name] = (0, v)
        return v
    except (OSError, ValueError):
        with _lock:
            hit = _cache.get("file:" + name)
        return hit[1] if hit else default


def read_csv(name):
    try:
        with (run.ROOT / name).open() as f:
            return [{k: (_num(v) if k not in ("ts", "symbol", "side", "reason", "strategy", "verdict", "done", "order", "trader", "action") else v) for k, v in r.items()}
                    for r in csv.DictReader(f)]
    except OSError:
        return []


def check_symbol(sym):
    if not sym or not SYMBOL_RE.match(sym):
        raise BadRequest("bad symbol")
    return sym


def with_entry_checks(trades, rows):
    """Add the 4-hour buy-timing verdict to each buy."""
    by = {(str(r.get("strategy") or ""), str(r["ts"]), r["symbol"]): r for r in rows}
    for t in trades:
        r = by.get((str(t.get("strategy") or ""), str(t["ts"]), t["symbol"])) if t.get("side") == "buy" else None
        if r:
            t["timing"] = {"verdict": r["verdict"], "run_up_pct": _num(r["run_up_pct"]), "cheaper_pct": _num(r["cheaper_pct"]),
                           "rose_pct": _num(r["rose_pct"]), "minutes_to_low": _num(r["minutes_to_low"])}
    return trades


def early_signs():
    """The big-move study's confirmed early signs, in plain English."""
    res = read_json("lab/moves/results.json", None)
    if not res or res.get("error"):
        return None
    from bot.lab.moves import describe
    down = read_json("lab/moves/drops/results.json", None) or {}
    return {"signs_down": [{"text": describe(c["conds"], flipped=True), "lift_learn": c["jump_lift_learn"], "lift_check": c["jump_lift_check"],
                            "jump_pct": c["drop_pct_check"], "drop_pct": c["jump_pct_check"], "n": c["n_check"]}
                           for c in down.get("confirmed", [])[:6]],"learn_until": res["learn_until"], "jump_pct": res["jump_pct_check"], "drop_pct": res["drop_pct_check"],
            "move_pct": res["move_pct"], "within_min": res["within_min"],
            "signs": [{"text": describe(c["conds"]), "lift_learn": c["jump_lift_learn"], "lift_check": c["jump_lift_check"],
                       "jump_pct": c["jump_pct_check"], "drop_pct": c["drop_pct_check"], "n": c["n_check"]}
                      for c in res.get("confirmed", [])[:8]]}


def top_traders():
    """Hyperliquid top traders: who we track, what they just did on our coins, and what we learned from them."""
    tr = read_json("lab/smart/traders.json", None)
    res = read_json("lab/smart/results.json", None)
    if not tr:
        return None
    names = {t["address"]: {"name": t.get("name") or (t["address"][:6] + "…" + t["address"][-4:]),
                            "roi_month": t["roi_month"], "pnl_month": t["pnl_month"]} for t in tr.get("traders", [])}
    ev = read_csv("lab/live/smart_events.csv") or read_csv("lab/smart/events.csv")
    from bot.smartmoney import our_coins
    coins = our_coins()
    if coins:
        ev = [e for e in ev if e.get("symbol") in coins]                  # older files may hold other coins
    recent = [{**e, "who": names.get(e["trader"], {"name": str(e["trader"])[:8]})} for e in ev[-60:]][::-1]
    out = {"updated": tr.get("updated"), "count": len(names), "recent": recent}
    if res and res.get("timing"):
        out.update(timing=res["timing"], holds=res.get("holds"), vs_contest=res.get("vs_contest_bot"), vs_lab=res.get("vs_lab"),
                   after_buys=res.get("after_their_buys"), normal=res.get("normal"), events=res.get("events"))
    return out


def with_exit_checks(trades, rows):
    """Add the 24-hour after-sale verdict to each sell."""
    by = {(str(r.get("strategy") or ""), str(r["ts"]), r["symbol"]): r for r in rows}
    for t in trades:
        r = by.get((str(t.get("strategy") or ""), str(t["ts"]), t["symbol"])) if t.get("side") == "sell" else None
        if r:
            t["after"] = {"verdict": r["verdict"], "missed_pct": _num(r["missed_pct"]), "dodged_pct": _num(r["dodged_pct"]),
                          "end_pct": _num(r["end_pct"]), "watched_hours": _num(r["watched_hours"])}
    return trades


def hours_state(past):
    """Per strategy: results in each part of the day (learn days / unseen check days), plus the hours tests."""
    s = read_json("lab/backtest/sessions.json", None)
    if not s:
        return None
    from bot.lab.sessions import SESSIONS
    return {"cut": s.get("cut"), "names": [[k, n] for k, n, _, _ in SESSIONS], "by": s.get("by_strategy", {}),
            "stress": {r["id"]: r.get("stress") for r in (past or {}).get("results", []) if r.get("stress")},
            "tests": (past or {}).get("hour_tests", [])}


def lab_state(prices=None):
    """Strategy lab: live scoreboard, latest lab trades, what the lab added/retired, and the past-price test."""
    prices = prices or {}
    live = read_json("lab/live/summary.json", None) or read_json("lab/live-summary.json", None)
    past = read_json("lab/backtest/results.json", None)
    strategies = read_json("lab/strategies.json", {}).get("strategies", [])
    info = {x["id"]: {"name": x.get("name"), "reason": x.get("reason"), "origin": x.get("origin"), "status": x.get("status")}
            for x in strategies}
    if live:
        live = json.loads(json.dumps(live))            # don't touch the cached copy
        for r in live.get("results", []):              # live profit on open lab trades
            for o in r.get("open", []):
                px = prices.get(o["symbol"])
                if px and o.get("cost"):
                    value = max(o["qty"] * (2 * o["entry"] - px), 0) if o.get("side") == "short" else px * o["qty"]
                    o["pnl_pct"], o["price"] = value / o["cost"] - 1, px
        for r in live.get("retired", []):
            r["reason"] = (info.get(r["id"]) or {}).get("reason")
    trades = read_csv("lab/live/trades.csv") or read_csv("lab/live-trades.csv")
    for t in trades:
        t["strategy"] = str(t.get("strategy"))
    trades = with_exit_checks(trades[-300:], read_csv("lab/live/after_exit.csv") or read_csv("lab/live-after-exit.csv"))
    trades = with_entry_checks(trades, read_csv("lab/live/entry_check.csv") or read_csv("lab/live-entry-check.csv"))
    return {"live": live, "past": {k: v for k, v in past.items() if k != "trades"} if past else None,
            "trades": trades[-300:], "changes": read_json("lab/changes.json", [])[-40:], "info": info,
            "early": early_signs(), "top": top_traders(), "hours": hours_state(past),
            "context": read_json("lab/live/context.json", None) or read_json("lab/context/latest.json", None)}


def lab_symbols():
    live = read_json("lab/live/summary.json", None) or {}
    return {o["symbol"] for r in live.get("results", []) for o in r.get("open", []) if SYMBOL_RE.match(o.get("symbol", ""))}


def build_state(data, now, watch=None):
    p = json.loads((run.ROOT / "config" / "params.json").read_text())
    led = read_json("state/ledger.json", None)
    ledger = Ledger(led) if led else Ledger.fresh(p)
    universe = read_json("state/universe.json", {}).get("symbols", [])
    watch = check_symbol(watch) if watch else None
    syms = sorted(set(ledger.positions) | {"BTC/USD"} | ({watch} if watch else set()) | lab_symbols())
    quotes = cached("q:" + ",".join(syms), 5, lambda: data.latest_quotes(syms))
    prices = {s: (q["ap"] + q["bp"]) / 2 for s, q in quotes.items() if q.get("ap") and q.get("bp")}

    positions = []
    for s, pos in ledger.positions.items():
        px = prices.get(s)
        value = pos["qty"] * (px or pos["entry"])
        positions.append({
            "symbol": s, "qty": pos["qty"], "entry": pos["entry"], "cost": pos["cost"], "stop": pos["stop"],
            "first_stop": pos["first_stop"], "trailing": pos["trailing"], "high": pos["high"],
            "opened": pos["opened"], "price": px, "value": value, "pnl": value - pos["cost"],
            "pnl_pct": value / pos["cost"] - 1, "to_stop_pct": (pos["stop"] / px - 1) if px else None})

    trades = with_entry_checks(with_exit_checks(read_csv("data/trades.csv"), read_csv("data/after_exit.csv")),
                               read_csv("data/entry_check.csv"))
    sells = [t for t in trades if t.get("side") == "sell"]
    wins = [t for t in sells if (t.get("pnl") or 0) > 0]
    tradable = ledger.tradable(prices)
    equity = [{"ts": r["ts"], "equity": r["equity"]} for r in read_csv("data/equity.csv") if r.get("equity") is not None]
    equity.append({"ts": now.isoformat(), "equity": tradable + ledger.vault, "live": True})
    hb = read_json("state/live.json", {})
    return {
        "now": now.isoformat(), "start_cash": p["start_cash"], "floor": p["floor"],
        "max_positions": p["max_positions"], "daily_halt_pct": p["daily_halt_pct"],
        "equity": tradable + ledger.vault, "tradable": tradable, "vault": ledger.vault, "cash": ledger.cash,
        "day_start": ledger.day_start, "positions": positions, "prices": prices,
        "closed": len(sells), "wins": len(wins), "realized": sum(t.get("pnl") or 0 for t in sells),
        "trades": trades[-200:], "equity_series": equity, "universe": universe,
        "market_view": run.market_view(now), "last_cycle": hb.get("last_cycle"),
        "cooldown": {s: t for s, t in ledger.cooldown.items() if datetime.fromisoformat(t) > now},
        "lab": lab_state(prices),
    }


def build_bars(data, now, symbol, tf):
    symbol = check_symbol(symbol)
    if tf not in HISTORY_DAYS:
        raise BadRequest("bad timeframe")

    def fetch():
        # pass the end of the current bar so the candle still forming is included
        end = now + timedelta(minutes=TF_MINUTES[tf])
        return data.bars([symbol], tf, now - timedelta(days=HISTORY_DAYS[tf]), end).get(symbol, [])
    return {"symbol": symbol, "tf": tf, "bars": cached(f"b:{symbol}:{tf}", 20, fetch)}


def build_price(data, symbol):
    symbol = check_symbol(symbol)
    q = cached("p:" + symbol, 1, lambda: data.latest_quotes([symbol])).get(symbol) or {}
    if not (q.get("ap") and q.get("bp")):
        return {"symbol": symbol, "price": None, "t": None}
    return {"symbol": symbol, "price": (q["ap"] + q["bp"]) / 2, "t": q.get("t")}


def make_handler(data):
    class Handler(BaseHTTPRequestHandler):
        def _send(self, code, body, ctype):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _json(self, obj, code=200):
            self._send(code, json.dumps(obj, allow_nan=False, default=str).encode(), "application/json")

        def do_GET(self):
            u = urlparse(self.path)
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            now = datetime.now(timezone.utc).replace(microsecond=0)
            try:
                if u.path in ("/", "/index.html"):
                    return self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
                if u.path == "/api/state":
                    return self._json(build_state(data, now, q.get("watch")))
                if u.path == "/api/bars":
                    return self._json(build_bars(data, now, q.get("symbol"), q.get("tf", "15Min")))
                if u.path == "/api/price":
                    return self._json(build_price(data, q.get("symbol")))
                return self._send(404, b"not found", "text/plain")
            except BadRequest as e:
                return self._json({"error": str(e)}, 400)
            except Exception:
                traceback.print_exc()
                return self._json({"error": "server error"}, 500)

        def log_message(self, *args):
            pass
    return Handler


def main():
    port = int(os.environ.get("DASH_PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), make_handler(market_data()))
    print(f"dashboard on port {port}", flush=True)
    watcher = Watcher()

    def watch():
        while not watcher.changed():
            time.sleep(30)
        print("new code arrived; restarting to use it", flush=True)
        server.shutdown()
    threading.Thread(target=watch, daemon=True).start()
    server.serve_forever()
    return 0


if __name__ == "__main__":
    sys.exit(main())
