"""Market data. The bot uses Coinbase prices (bot/coinbase.py) since 2026-12-07: Alpaca's own data only covers its
small exchange (most candles had zero volume; see lab/data-check.md). AlpacaData stays for finding which coins Alpaca
can trade (where real money would go) and for the data check. Use market_data() to get the source in use."""
import time
from datetime import datetime, timedelta

import requests

BASE = "https://data.alpaca.markets/v1beta3/crypto/us"
CANDIDATES = [
    "BTC", "ETH", "SOL", "XRP", "DOGE", "SHIB", "PEPE", "BONK", "WIF", "TRUMP", "FLOKI", "AVAX", "LINK",
    "LTC", "BCH", "UNI", "AAVE", "DOT", "XTZ", "SUSHI", "YFI", "CRV", "BAT", "GRT", "MKR", "ARB", "ONDO",
    "RENDER", "SUI", "ADA", "HYPE", "POL", "LDO", "SKY", "FIL", "ATOM", "NEAR", "APT", "TON", "TAO",
]
TF_MINUTES = {"1Min": 1, "5Min": 5, "15Min": 15, "1Hour": 60}


SOURCE = "coinbase"


def market_data():
    """The price source every part of the bot uses."""
    if SOURCE == "coinbase":
        from bot.coinbase import CoinbaseData
        return CoinbaseData()
    return AlpacaData()


def _parse(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


class AlpacaData:
    def __init__(self, session=None):
        self.s = session or requests.Session()
        self.calls = 0

    def _get(self, path, params, tries=4):
        for attempt in range(tries):
            self.calls += 1
            try:
                r = self.s.get(BASE + path, params=params, timeout=20)
            except requests.RequestException:
                time.sleep(2 * (attempt + 1))
                continue
            if r.status_code == 200:
                return r.json()
            if r.status_code in (400, 404, 422):
                return None
            time.sleep(3 * (attempt + 1))
        return None

    def latest_quotes(self, symbols):
        j = self._get("/latest/quotes", {"symbols": ",".join(symbols)})
        return (j or {}).get("quotes") or {}

    def discover_universe(self):
        """USD pairs that Alpaca actually quotes."""
        syms = [f"{c}/USD" for c in CANDIDATES]
        quotes = self.latest_quotes(syms)
        if not quotes:          # one bad symbol can fail a batch: ask one at a time
            for s in syms:
                quotes.update(self.latest_quotes([s]))
        return sorted(s for s, q in quotes.items() if q.get("ap", 0) > 0 and q.get("bp", 0) > 0)

    def bars(self, symbols, timeframe, start, now):
        """Completed bars only, oldest first: {symbol: [{"t","o","h","l","c","v"}, ...]}"""
        out, token = {s: [] for s in symbols}, None
        params = {"symbols": ",".join(symbols), "timeframe": timeframe,
                  "start": start.strftime("%Y-%m-%dT%H:%M:%SZ"), "limit": 10000}
        for _ in range(20):
            if token:
                params["page_token"] = token
            j = self._get("/bars", params)
            if not j:
                break
            for s, bars in (j.get("bars") or {}).items():
                out.setdefault(s, []).extend(bars)
            token = j.get("next_page_token")
            if not token:
                break
        width = timedelta(minutes=TF_MINUTES[timeframe])
        for s in out:
            out[s] = sorted((b for b in out[s] if _parse(b["t"]) + width <= now), key=lambda b: b["t"])
        return out
