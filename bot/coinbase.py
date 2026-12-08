"""Coinbase market data (free, no login) - real market prices from the biggest US exchange.

Why: Alpaca's own price data only covers trades on Alpaca's small exchange, so candles are often empty and volume
is tiny or zero, which throws off signals like "2x normal volume". Brandon chose (2026-12-07): Coinbase prices for
signals and paper fills, Alpaca's fees (real money would trade on Alpaca, whose prices are kept close to Coinbase's
by Alpaca's price-band protection).

Same interface as bot.data.AlpacaData: bars(), latest_quotes(), discover_universe().
Public API: https://api.exchange.coinbase.com (about 10 requests a second per server; we stay below that).
"""
import threading
import time
from datetime import datetime, timedelta, timezone

import requests

BASE = "https://api.exchange.coinbase.com"
GRANULARITY = {"1Min": 60, "5Min": 300, "15Min": 900, "1Hour": 3600, "1Day": 86400}
MAX_CANDLES = 300                 # per request
PACE_S = 0.13                     # at most ~7 requests a second from each process


def product(symbol):
    return symbol.replace("/", "-")


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class CoinbaseData:
    name = "coinbase"

    def __init__(self, session=None, pace=PACE_S):
        self.s = session or requests.Session()
        self.s.headers.setdefault("User-Agent", "claude-crypto-bot")
        self.pace, self.calls, self._last, self._lock = pace, 0, 0.0, threading.Lock()
        self._products, self._products_at = None, 0.0

    def _get(self, path, params=None, tries=5):
        for attempt in range(tries):
            with self._lock:
                wait = self._last + self.pace - time.monotonic()
                if wait > 0:
                    time.sleep(wait)
                self._last = time.monotonic()
                self.calls += 1
            try:
                r = self.s.get(BASE + path, params=params, timeout=20)
            except requests.RequestException:
                time.sleep(1.5 * (attempt + 1))
                continue
            if r.status_code == 200:
                return r.json()
            if r.status_code in (400, 404):
                return None
            time.sleep(1.0 * (attempt + 1))        # 429 (too fast) or a hiccup: back off and retry
        return None

    def products(self):
        """Coinbase USD pairs that are trading right now, as {"BTC/USD", ...} (refreshed hourly)."""
        if self._products is None or time.monotonic() - self._products_at > 3600:
            j = self._get("/products") or []
            got = {p["id"].replace("-", "/") for p in j
                   if p.get("quote_currency") == "USD" and p.get("status") == "online" and not p.get("trading_disabled")}
            if got:
                self._products, self._products_at = got, time.monotonic()
        return self._products or set()

    def latest_quotes(self, symbols):
        """{symbol: {"ap": ask, "bp": bid, "t": time}} for coins Coinbase has right now."""
        out = {}
        for s in symbols:
            j = self._get(f"/products/{product(s)}/ticker")
            try:
                ap, bp = float(j["ask"]), float(j["bid"])
            except (TypeError, KeyError, ValueError):
                continue
            if ap > 0 and bp > 0:
                out[s] = {"ap": ap, "bp": bp, "t": j.get("time")}
        return out

    def bars(self, symbols, timeframe, start, now):
        """Completed candles only, oldest first: {symbol: [{"t","o","h","l","c","v"}, ...]}.
        Coinbase skips minutes with no trades, so there can be gaps; that's real (nothing traded)."""
        g = GRANULARITY[timeframe]
        out = {}
        for s in symbols:
            seen, t0 = {}, int(start.timestamp()) // g * g
            end = int(now.timestamp())
            while t0 < end:
                t1 = min(t0 + g * (MAX_CANDLES - 1), end)    # inclusive range: stay under 300
                j = self._get(f"/products/{product(s)}/candles",
                              {"granularity": g, "start": iso(t0), "end": iso(t1)})
                if j is None:
                    break
                for row in j:                       # [time, low, high, open, close, volume], newest first
                    try:
                        ts, lo, hi, op, cl, vol = row[:6]
                    except (TypeError, ValueError):
                        continue
                    if ts >= t0 and ts + g <= end:  # finished candles only
                        seen[ts] = {"t": iso(ts), "o": float(op), "h": float(hi), "l": float(lo), "c": float(cl),
                                    "v": float(vol)}
                t0 = t1
            out[s] = [seen[k] for k in sorted(seen)]
        return out

    def discover_universe(self):
        """Coins Claude's bot may trade: quoted on Alpaca (where real money would trade) and listed on Coinbase."""
        from bot.data import AlpacaData
        alpaca = set(AlpacaData().discover_universe())
        cb = self.products()
        return sorted(alpaca & cb) if cb else sorted(alpaca)
