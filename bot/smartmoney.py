"""Top traders on Hyperliquid: who they are, and what they buy and sell on our coins.

Hyperliquid is a crypto exchange that runs on a public blockchain, so every trader's trades are public. Its free API
gives the leaderboard and each wallet's fills (no login, no key). Brandon asked (2026-12-08) to track top traders to
find strategies; this is the crypto version of the Kalshi/Polymarket "smart money" apps.

- pick(): from the leaderboard, consistent winners only: profitable this month AND all-time, real account sizes,
  sensible returns (no lottery tickets), and not market-making/high-frequency bots (volume far beyond their size).
- events(): their fills on our coins, grouped into one event per trader, coin and direction within 5 minutes.
  Bullish = opening or adding a long, or flipping short to long; bearish = opening a short or flipping long to short.
  (Closing a position is recorded but is neither: people close for many reasons.)
- Collector: runs inside the lab service on the server, polling the tracked traders every few minutes.

Honest limit: traders are picked *because* they did well recently, so their recent past always looks good. Copying
them is therefore only judged live, going forward (the "smart_money" lab strategies are live-only).
"""
import csv
import json
import math
import os
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

INFO_URL = "https://api.hyperliquid.xyz/info"
LEADERBOARD_URL = "https://stats-data.hyperliquid.xyz/Mainnet/leaderboard"
PACE_S = 1.1                       # the public API allows about 60 fill lookups a minute per server
THOUSANDS = {"PEPE", "BONK", "SHIB", "FLOKI"}         # Hyperliquid lists these as kPEPE etc. (1,000 coins per unit)
ALIASES = {"RNDR": "RENDER", "MATIC": "POL"}
BULL = {"Open Long", "Short > Long"}
BEAR = {"Open Short", "Long > Short"}
FIELDS = ["ts", "trader", "symbol", "action", "usd", "px", "fills"]

# who counts as a consistent winner
MIN_ACCOUNT = 100_000
MIN_MONTH_VLM = 1_000_000
MAX_TURNOVER = 300                 # month volume / account value; above this it's a market-making or HFT bot
ROI_RANGE = (0.03, 5.0)            # month return between 3% and 500%
TRACK = 40


def symbol_for(coin):
    """Hyperliquid coin name -> our symbol ("kPEPE" -> "PEPE/USD"), or None for spot/other markets."""
    if not coin or coin.startswith("@") or ":" in coin:
        return None
    base = coin[1:] if coin.startswith("k") and coin[1:] in THOUSANDS else coin
    return f"{ALIASES.get(base, base)}/USD"


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def parse_leaderboard(j):
    out = []
    for r in (j or {}).get("leaderboardRows", []):
        w = {name: v for name, v in r.get("windowPerformances", [])}
        row = {"address": r.get("ethAddress"), "name": r.get("displayName"), "account": _f(r.get("accountValue"))}
        for k in ("day", "week", "month", "allTime"):
            v = w.get(k) or {}
            row[f"pnl_{k}"], row[f"roi_{k}"], row[f"vlm_{k}"] = _f(v.get("pnl")), _f(v.get("roi")), _f(v.get("vlm"))
        if row["address"]:
            out.append(row)
    return out


def pick(rows, n=TRACK):
    """Consistent winners, best first."""
    ok = [r for r in rows
          if r["account"] >= MIN_ACCOUNT and r["pnl_month"] > 0 and r["pnl_allTime"] > 0 and r["pnl_week"] >= 0
          and ROI_RANGE[0] <= r["roi_month"] <= ROI_RANGE[1] and r["vlm_month"] >= MIN_MONTH_VLM
          and r["vlm_month"] / r["account"] <= MAX_TURNOVER]
    # steady money-makers: this month's return, weighted toward bigger accounts and proven all-time profit
    ok.sort(key=lambda r: -(r["roi_month"] * math.log10(r["account"]) * (1 + min(r["pnl_allTime"] / r["account"], 3))))
    return ok[:n]


class Hyperliquid:
    def __init__(self, session=None, pace=PACE_S):
        self.s = session or requests.Session()
        self.pace, self._last, self._lock, self.calls = pace, 0.0, threading.Lock(), 0

    def _wait(self):
        with self._lock:
            w = self._last + self.pace - time.monotonic()
            if w > 0:
                time.sleep(w)
            self._last = time.monotonic()
            self.calls += 1

    def leaderboard(self):
        for attempt in range(3):
            try:
                r = self.s.get(LEADERBOARD_URL, timeout=120)
                if r.status_code == 200:
                    return parse_leaderboard(r.json())
            except (requests.RequestException, ValueError):
                pass
            time.sleep(5 * (attempt + 1))
        return []

    def fills(self, address, start, end=None):
        """All fills of one wallet from `start` (datetime), oldest first. Pages by time; Hyperliquid keeps each
        wallet's 10,000 most recent fills."""
        out, seen, t0 = [], set(), int(start.timestamp() * 1000)
        t1 = int((end or datetime.now(timezone.utc)).timestamp() * 1000)
        for _ in range(40):
            body = {"type": "userFillsByTime", "user": address, "startTime": t0, "endTime": t1, "aggregateByTime": True}
            j = None
            for attempt in range(4):
                self._wait()
                try:
                    r = self.s.post(INFO_URL, json=body, timeout=30)
                    if r.status_code == 200:
                        j = r.json()
                        break
                    if r.status_code in (400, 422):
                        return out
                except (requests.RequestException, ValueError):
                    pass
                time.sleep(2 * (attempt + 1))
            if not j:
                break
            new = [f for f in j if (f.get("tid"), f.get("hash"), f.get("time")) not in seen]
            for f in new:
                seen.add((f.get("tid"), f.get("hash"), f.get("time")))
            out += new
            if len(j) < 400 or not new:          # a short page means we have everything up to t1
                break
            t0 = max(f["time"] for f in j)       # inclusive: the next page may repeat this moment (deduped above)
        out.sort(key=lambda f: f["time"])
        return out


def our_coins():
    """The coins Claude's bot trades (state/universe.json); None if unknown (then every coin is kept)."""
    try:
        return set(json.loads((Path(__file__).resolve().parent.parent / "state" / "universe.json").read_text())["symbols"])
    except (OSError, ValueError, KeyError):
        return None


def events(fills, trader, merge_min=5, coins=None):
    """Group a wallet's fills on our coins into events: one per coin and direction within merge_min minutes."""
    out = []
    for f in sorted(fills, key=lambda f: f["time"]):
        sym = symbol_for(f.get("coin"))
        if not sym or (coins is not None and sym not in coins):
            continue
        d = f.get("dir", "")
        action = "buy" if d in BULL else "sell" if d in BEAR else "close long" if d == "Close Long" else \
            "close short" if d == "Close Short" else None
        if not action:
            continue
        ts = datetime.fromtimestamp(f["time"] / 1000, timezone.utc)
        usd = _f(f.get("px")) * _f(f.get("sz"))
        same = [e for e in out[-10:] if e["symbol"] == sym and e["action"] == action
                and ts - datetime.fromisoformat(e["ts"]) <= timedelta(minutes=merge_min)]
        if same:
            e = same[-1]
            e["px"] = (e["px"] * e["usd"] + _f(f.get("px")) * usd) / (e["usd"] + usd) if e["usd"] + usd else e["px"]
            e["usd"] += usd
            e["fills"] += 1
        else:
            out.append({"ts": ts.isoformat(), "trader": trader, "symbol": sym, "action": action, "usd": usd,
                        "px": _f(f.get("px")), "fills": 1})
    return out


def read_events(path):
    try:
        with Path(path).open() as f:
            rows = list(csv.DictReader(f))
    except OSError:
        return []
    for r in rows:
        r["usd"], r["px"], r["fills"] = _f(r["usd"]), _f(r["px"]), int(_f(r["fills"]))
    return rows


def write_events(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".csv.tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def recent(rows, symbol, now, minutes):
    """Events on one coin in the last `minutes` (for the strategies)."""
    cut = now - timedelta(minutes=minutes)
    return [r for r in rows if r["symbol"] == symbol and cut <= datetime.fromisoformat(r["ts"]) <= now]


class Collector:
    """Runs in the lab service: every few minutes, fetch new fills of the tracked traders and keep 30 days of events
    in lab/live/smart_events.csv. Never raises: problems are logged and retried next round."""

    def __init__(self, folder, traders_path, client=None, every_s=180, log=print):
        self.path, self.traders_path = Path(folder) / "smart_events.csv", Path(traders_path)
        self.hl, self.every, self.log = client or Hyperliquid(), every_s, log
        self.lock = threading.Lock()
        self.rows = read_events(self.path)
        self.seen_to = {}

    def traders(self):
        try:
            return [t["address"] for t in json.loads(self.traders_path.read_text()).get("traders", [])]
        except (OSError, ValueError, KeyError):
            return []

    def sweep(self, now=None):
        now = now or datetime.now(timezone.utc)
        new = []
        for addr in self.traders():
            start = self.seen_to.get(addr, now - timedelta(hours=6))
            try:
                fills = self.hl.fills(addr, start, now)
            except Exception as e:                    # noqa: BLE001
                self.log(f"top-trader fetch failed for {addr[:8]}: {e}")
                continue
            if fills:                                 # next time, start just after the newest fill we have
                self.seen_to[addr] = datetime.fromtimestamp((fills[-1]["time"] + 1) / 1000, timezone.utc)
            new += events(fills, addr, coins=our_coins())
        with self.lock:
            have = {(r["trader"], r["symbol"], r["action"], r["ts"][:16]) for r in self.rows}
            add = [e for e in new if (e["trader"], e["symbol"], e["action"], e["ts"][:16]) not in have]
            cut = (now - timedelta(days=30)).isoformat()
            self.rows = sorted([r for r in self.rows if r["ts"] >= cut] + add, key=lambda r: r["ts"])
            write_events(self.path, self.rows)
        return add

    def snapshot(self):
        with self.lock:
            return list(self.rows)

    def run(self):
        while True:
            try:
                got = self.sweep()
                if got:
                    self.log(f"top traders: {len(got)} new trades on our coins")
            except Exception as e:                    # noqa: BLE001
                self.log(f"top-trader sweep failed: {e}")
            time.sleep(self.every)

    def start(self):
        threading.Thread(target=self.run, daemon=True, name="smart-money").start()
        return self
