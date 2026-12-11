"""Where real money would trade: Coinbase US perpetual-style futures (Brandon, 2026-12-08: "if we trade real money it
will be using Coinbase ... if shorting is the most profitable I wouldn't rule it out").

Why futures and not Coinbase spot: since Sept 16, 2026 US spot on Coinbase Advanced starts at 0.50% (limit) / 0.90%
(market) per order, about 1.8% for a buy and a sell, which no short-term strategy survives. US perpetual-style
futures (Coinbase Financial Markets) charge about 0.02-0.05% plus $0.15 per contract, allow longs and shorts, and
have an API. So every lab strategy (except A, which mirrors the contest bot) is costed as a Coinbase futures trade:

  per side = 0.05% fee + $0.15 per contract (as a share of one contract's value) + slippage (bigger on smaller coins)
  plus funding: 0.001% an hour of the position (charged to longs and shorts alike, to stay on the safe side)

and only coins that have a Coinbase US perpetual-style contract can be traded. The list and contract sizes come from
Coinbase's public product list (no login), refreshed by the daily job into lab/venue/coinbase_futures.json; if that
fails, a built-in list is used. Confirm fees on the order preview before any real money.
"""
import json
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent.parent
PATH = ROOT / "lab" / "venue" / "coinbase_futures.json"
PRODUCTS_URL = "https://api.coinbase.com/api/v3/brokerage/market/products"
FEE = 0.0005                    # per side, Coinbase Advanced futures (docs: 0.05%; "as low as 0.02%")
CONTRACT_FEE_USD = 0.15         # per contract per side (exchange, NFA, clearing)
FUNDING_PER_HOUR = 0.00001      # 0.001% an hour, paid by longs and shorts alike in the lab (conservative)
MAJORS = {"BTC", "ETH", "SOL", "XRP"}
SLIP_MAJOR, SLIP_OTHER = 0.0003, 0.0008
DEFAULT_CONTRACT_FEE = 0.0004   # when a contract's value is unknown: 0.04% per side
# Coinbase US perpetual-style futures on 2026-12-08 (from Grok's venue research; replaced by the live list when fetched)
FALLBACK = ["AAVE", "ADA", "AVAX", "BCH", "BNB", "BTC", "DOGE", "DOT", "ENA", "ETH", "HBAR", "HYPE", "LINK", "LTC",
            "NEAR", "ONDO", "SOL", "SUI", "XLM", "XRP", "ZEC"]

_cache = {"at": None, "data": None}


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _us_perp_style(p, d):
    """A Coinbase US perpetual-style contract (Coinbase Derivatives, ids ending "-CDE", 5-year expiry), not an
    international perp ("-PERP-INTX": not open to US residents) or a monthly future."""
    pid = str(p.get("product_id", "")).upper()
    if not pid.endswith("-CDE"):
        return False
    if "PERP" in str(d.get("contract_expiry_type", "")).upper() or "PERP" in str(p.get("display_name", "")).upper():
        return True
    exp = str(d.get("contract_expiry") or "")[:4]
    return exp.isdigit() and int(exp) >= 2029


def fetch(session=None):
    """{base: {"contract_size", "price", "product_id", "volume_usd"}} for every Coinbase US perpetual-style contract,
    or {} on failure."""
    s = session or requests.Session()
    out = {}
    try:
        r = s.get(PRODUCTS_URL, params={"product_type": "FUTURE", "limit": 1000}, timeout=30,
                  headers={"User-Agent": "claude-crypto-bot"})
        if r.status_code != 200:
            return {}
        for p in r.json().get("products", []):
            d = p.get("future_product_details") or {}
            if not _us_perp_style(p, d):
                continue
            base = (d.get("contract_root_unit") or p.get("base_display_symbol") or "").upper()
            size, price = _f(d.get("contract_size")), _f(p.get("price"))
            vol = _f(p.get("approximate_quote_24h_volume")) or ((_f(p.get("volume_24h")) or 0) * (price or 0) * (size or 1))
            if base and (base not in out or (vol or 0) > (out[base].get("volume_usd") or 0)):
                out[base] = {"contract_size": size, "price": price, "product_id": p.get("product_id"), "volume_usd": vol}
    except (requests.RequestException, ValueError, TypeError, AttributeError):
        return {}
    return out


def refresh(path=None, session=None):
    """Daily job: save the live list (keeps the old file if Coinbase can't be reached)."""
    path = Path(path or PATH)
    data = fetch(session)
    if data:
        from datetime import datetime, timezone
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"source": PRODUCTS_URL, "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                    "contracts": data}, indent=1))
    _cache["data"] = None
    return data


def contracts(path=None):
    if _cache["data"] is None:
        try:
            _cache["data"] = json.loads(Path(path or PATH).read_text())["contracts"]
        except (OSError, ValueError, KeyError):
            _cache["data"] = {b: {} for b in FALLBACK}
    return _cache["data"]


def info(path=None):
    """Where the contract list came from: {"from": "saved file" or "built-in list", "updated", "contracts"}."""
    try:
        d = json.loads(Path(path or PATH).read_text())
        return {"from": "saved file", "updated": d.get("updated"), "contracts": len(d["contracts"])}
    except (OSError, ValueError, KeyError):
        return {"from": "built-in list", "updated": None, "contracts": len(FALLBACK)}


def base(symbol):
    return symbol.split("/")[0].upper()


MAX_EXTRA = 12                # extra coins the lab watches beyond the contest list (busiest US contracts first)


def lab_symbols(symbols):
    """The coins the lab watches: the contest bot's list plus the busiest coins with a Coinbase US perpetual-style
    contract (at most MAX_EXTRA more; ones without a Coinbase price history simply drop out)."""
    have = set(symbols)
    # Coinbase's stock-index contracts (US 500, tech, AI, ... ids like TEK-...-CDE, stored as CDETEK) are not coins and
    # have no Coinbase price history: they used to take 5 of the 12 extra slots and then drop out (2026-12-10)
    extra = sorted((b for b in contracts() if f"{b}/USD" not in have and not b.startswith("CDE")),
                   key=lambda b: -((contracts()[b] or {}).get("volume_usd") or 0))
    return sorted(have | {f"{b}/USD" for b in extra[:MAX_EXTRA]})


# Coinbase quotes these futures per 1,000 tokens (2026-12-10: PEPE futures 0.003583 vs spot 3.65e-6), so a spot price
# times the contract size is 1,000 times too small (idea panel 2026-12-10: PEPE was charged ~1.1% a side, not ~0.1%)
PRICE_SCALE = {"PEPE": 1000.0, "SHIB": 1000.0, "BONK": 1000.0, "FLOKI": 1000.0}


def price_scale(b):
    """Futures price units per spot price unit for this coin (1 for most)."""
    return PRICE_SCALE.get(b, 1.0)


def contract_value(symbol, price):
    """Dollar value of one contract at this (spot) price, or None if the contract size is unknown."""
    b = base(symbol)
    c = contracts().get(b) or {}
    size = c.get("contract_size")
    return size * price * price_scale(b) if size and price else None


def whole_contracts(p, symbol, price, dollars):
    """A futures account trades whole contracts: round the trade down to them (0 = too small for one contract)."""
    if p.get("venue") != "cb_futures":
        return dollars
    cv = contract_value(symbol, price)
    if not cv:
        return dollars
    return int(dollars // cv) * cv


def listed(symbol):
    return base(symbol) in contracts()


def cost(symbol, price=None):
    """{"fee", "slippage"} per side for one trade of this coin. The $0.15 per-contract fee is a share of one contract's
    value at TODAY's saved futures price, not at the price passed in: a replay of 2020 (ETH at $130) would otherwise be
    charged as if contracts were tiny, and coins quoted per 1,000 tokens would be charged 1,000 times too much (idea
    panel 2026-12-10). The price passed in is only used when no futures price is saved."""
    b = base(symbol)
    c = contracts().get(b) or {}
    ref = c.get("price") or (price or 0) * price_scale(b)
    value = (c.get("contract_size") or 0) * ref
    per_contract = CONTRACT_FEE_USD / value if value > 0 else DEFAULT_CONTRACT_FEE
    return {"fee": FEE + min(per_contract, 0.01), "slippage": SLIP_MAJOR if b in MAJORS else SLIP_OTHER}


def params(p, symbol, price=None, pos=None, now=None):
    """The strategy's settings with this coin's Coinbase futures costs (unchanged unless p["venue"] is set). For a
    long being closed, the funding for the hours held is added to the exit fee (shorts already pay it)."""
    k = p.get("cost_x", 1.0)             # 2 = costs doubled: the stress test for "does it still win if trading costs more"
    if p.get("venue") != "cb_futures":
        return p if k == 1.0 else {**p, "fee": p["fee"] * k, "slippage": p["slippage"] * k,
                                   "funding_per_hour": p.get("funding_per_hour", FUNDING_PER_HOUR) * k}
    c = cost(symbol, price)
    q = {**p, "fee": c["fee"] * k, "slippage": c["slippage"] * k,
         "funding_per_hour": p.get("funding_per_hour", FUNDING_PER_HOUR) * k}
    if pos is not None and now is not None and pos.get("side") != "short":
        from datetime import datetime
        held = (now - datetime.fromisoformat(pos["opened"])).total_seconds() / 3600
        q["fee"] += max(0.0, held) * q["funding_per_hour"]
    return q
