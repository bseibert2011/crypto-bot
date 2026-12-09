"""Open-interest history from Coinalyze (Brandon's account, 2026-12-08). Open interest = how much borrowed money is
bet on a coin's futures; rising open interest means new bets are coming in, falling means bets are being closed or
wiped out. The lab already sees it live (Hyperliquid, bot/lab/context.py) but had no history, so the big-move study
couldn't test it. Coinalyze keeps ~2,000 points per coin for intraday steps; at 2-hour steps that covers ~160 days.
Each day's download is saved (bot/lab/cache.py), so our own history keeps growing past what Coinalyze keeps.

Source: Binance USDT perpetuals (the biggest futures market), in US dollars. Key: the COINALYZE_API_KEY secret
(GitHub Actions only; never in the repo). Without it the lab simply runs without this data.
Liquidations are left to Grok's lab (we read its findings in its feed), so the two labs don't test the same thing.
"""
import os
import time
from datetime import datetime, timezone

import requests

BASE = "https://api.coinalyze.net/v1"
INTERVAL, STEP_H = "2hour", 2
PACE_S = 1.6                    # 40 calls a minute allowed; one call per coin


class Coinalyze:
    def __init__(self, key=None, session=None, pace=PACE_S, log=print):
        self.key = key or os.environ.get("COINALYZE_API_KEY")
        self.s, self.pace, self.log, self._last = session or requests.Session(), pace, log, 0.0

    def ok(self):
        return bool(self.key)

    def _get(self, path, params=None):
        for attempt in range(4):
            wait = self._last + self.pace - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self._last = time.monotonic()
            try:
                r = self.s.get(BASE + path, params=params, headers={"api_key": self.key}, timeout=30)
            except requests.RequestException:
                time.sleep(3 * (attempt + 1))
                continue
            if r.status_code == 200:
                return r.json()
            if r.status_code == 429:
                time.sleep(float(r.headers.get("Retry-After", 10)) + 1)
                continue
            if r.status_code in (400, 401, 403, 404):
                self.log(f"coinalyze: {path} -> HTTP {r.status_code}")
                return None
            time.sleep(3 * (attempt + 1))
        return None

    def symbols(self, coins):
        """{"BTC/USD": "BTCUSDT_PERP.A", ...}: each coin's Binance USDT perpetual on Coinalyze."""
        ex = self._get("/exchanges") or []
        binance = next((e.get("code") for e in ex if "binance" in str(e.get("name", "")).lower()), "A")
        mk = self._get("/future-markets") or []
        by = {}
        for m in mk:
            if (m.get("is_perpetual") and m.get("exchange") == binance and str(m.get("quote_asset", "")).upper() == "USDT"
                    and str(m.get("margined", "")).upper() == "STABLE"):
                by.setdefault(str(m.get("base_asset", "")).upper(), m["symbol"])
        alias = {"PEPE": "1000PEPE", "SHIB": "1000SHIB", "BONK": "1000BONK", "FLOKI": "1000FLOKI"}
        out = {}
        for c in coins:
            base = c.split("/")[0].upper()
            sym = by.get(base) or by.get(alias.get(base, ""))
            if sym:
                out[c] = sym
        return out

    def history(self, symbol, start, end):
        """[(time the step ends, open interest in USD)] oldest first."""
        j = self._get("/open-interest-history", {"symbols": symbol, "interval": INTERVAL, "convert_to_usd": "true",
                                                "from": int(start.timestamp()), "to": int(end.timestamp())})
        out = []
        for row in j or []:
            for p in row.get("history") or []:
                try:
                    out.append((datetime.fromtimestamp(int(p["t"]) + STEP_H * 3600, timezone.utc), float(p["c"])))
                except (KeyError, TypeError, ValueError):
                    continue
        return sorted(out)


def fetch(coins, start, end, client=None, log=print):
    """{coin: [(time, oi_usd)]} with saved history merged in; {} without a key."""
    from bot.lab import cache
    cz = client or Coinalyze(log=log)
    if not cz.ok():
        log("coinalyze: no COINALYZE_API_KEY, skipping open-interest history")
        return {}
    syms = cz.symbols(coins)
    out = {}
    for c, sym in syms.items():
        have = [(datetime.fromisoformat(t), v) for t, v in (cache.load("oi", c) or [])]
        new = cz.history(sym, start, end)
        merged = dict(have)
        merged.update(dict(new))
        rows = sorted((t, v) for t, v in merged.items() if t >= start)
        if rows:
            cache.save("oi", c, [(t.isoformat(), v) for t, v in sorted(merged.items())])
            out[c] = rows
    log(f"coinalyze: open-interest history for {len(out)} of {len(coins)} coins ({len(syms)} found on Binance)")
    return out
