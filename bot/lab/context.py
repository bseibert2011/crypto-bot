"""Market context: the "why" behind moves that price charts alone don't show (Brandon, 2026-12-08: track everything
that could give us an edge).

For every coin and moment, ctx() gives (None where unknown):
  funding     Hyperliquid funding rate per hour (+ = longs pay shorts: longs crowded; - = shorts crowded)
  premium     futures price vs the index price (+ = futures richer: eager longs)
  oi_chg      change in open interest (leveraged money in the coin) over the last hour, % (live only: no history)
  oi_2h, oi_24h  open interest change over 2 / 24 hours (Coinalyze history in the daily job, bot/lab/oi.py;
              live: from Hyperliquid snapshots)
  fng         Fear & Greed index for the day (0 = extreme fear, 100 = extreme greed)
  ret7, ret30 the coin's change over the last 7 / 30 days
  ret3        the coin's change over the last 3 finished days (a fast flush or rip; Claude review 2026-12-09)
  rank7       where the coin ranks among ours by 7-day change (1 = strongest, 0 = weakest)
  btc_regime  Bitcoin vs its 50-day average (+5% = clear uptrend, -5% = clear downtrend)
  ma50        the coin vs its own 50-day average
  dhigh20     yesterday's close vs the highest high of the 20 days before (>= 0: a new 20-day high)
  dlow20      yesterday's close vs the lowest low of the 20 days before (<= 0: a new 20-day low)
  vol_d       the coin's daily swings over the last 3 days vs the last 30 (above 1: unusually wild)
  Stock market (Brandon, 2026-12-08: do stocks and crypto move together, and does one lead?), from finished hourly
  bars of the regular US session (9:30-16:00 ET), each vs the previous session's close:
  spx_day     S&P 500 (SPY) today        ndx_day  Nasdaq 100 (QQQ)     dow_day  Dow (DIA)    small_day  Russell 2000 (IWM)
  vix_day     VIX, Wall Street's fear gauge   dxy_day  US dollar index   tnx_day  10-year Treasury yield
  coin_day, mstr_day, ibit_day   Coinbase, MicroStrategy and the iShares Bitcoin ETF
  spx_1h      S&P 500 over the last finished hour (only while the stock market is open; else unknown)
  Outside market hours the "_day" numbers keep the last session's change (what a trader would know).
Daily numbers use finished days only (UTC), so nothing peeks ahead.

Sources (all free, no login): Hyperliquid (funding, open interest, premium), alternative.me (Fear & Greed),
Coinbase (daily candles), Yahoo Finance (hourly stock bars). Hyperliquid is only read, never traded on.
"""
import bisect
import json
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from zoneinfo import ZoneInfo

import requests

from bot import smartmoney as sm

ET = ZoneInfo("America/New_York")

FNG_URL = "https://api.alternative.me/fng/"
STOCKS = {"spx": "SPY", "ndx": "QQQ", "dow": "DIA", "small": "IWM", "vix": "^VIX", "dxy": "DX-Y.NYB", "tnx": "^TNX",
          "coin": "COIN", "mstr": "MSTR", "ibit": "IBIT"}
STOCK_KEYS = [k + "_day" for k in STOCKS] + ["spx_1h"]
OI_KEYS = ["oi_2h", "oi_24h"]   # open interest change over 2 h / 24 h (Coinalyze history, or live Hyperliquid snapshots)
YAHOO_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{}"
KEYS = ["funding", "premium", "oi_chg", "fng", "ret3", "ret7", "ret30", "rank7", "btc_regime", "ma50", "dhigh20", "dlow20",
        "vol_d"] + STOCK_KEYS + OI_KEYS
REGIME_BAND = 0.03          # Bitcoin within 3% of its 50-day average = choppy


def hl_coin(symbol):
    base = symbol.split("/")[0]
    rev = {v: k for k, v in sm.ALIASES.items()}
    base = rev.get(base, base)
    return "k" + base if base in sm.THOUSANDS else base


def regime(btc_regime):
    if btc_regime is None:
        return None
    return "up" if btc_regime > REGIME_BAND else "down" if btc_regime < -REGIME_BAND else "chop"


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


class Sources:
    """Fetches context data. Safe to call often: Hyperliquid calls are paced by smartmoney.Hyperliquid."""

    def __init__(self, hl=None, session=None):
        self.hl = hl or sm.Hyperliquid()
        self.s = session or requests.Session()

    def _info(self, body):
        for attempt in range(4):
            self.hl._wait()
            try:
                r = self.hl.s.post(sm.INFO_URL, json=body, timeout=30)
                if r.status_code == 200:
                    return r.json()
                if r.status_code in (400, 422):
                    return None
            except (requests.RequestException, ValueError):
                pass
            time.sleep(2 * (attempt + 1))
        return None

    def funding_history(self, symbol, start, end=None):
        """[(time, rate, premium)] oldest first."""
        t0, t1 = int(start.timestamp() * 1000), int((end or datetime.now(timezone.utc)).timestamp() * 1000)
        out, seen = [], set()
        for _ in range(60):
            j = self._info({"type": "fundingHistory", "coin": hl_coin(symbol), "startTime": t0, "endTime": t1})
            if not j:
                break
            new = [x for x in j if x.get("time") not in seen]
            for x in new:
                seen.add(x["time"])
                out.append((datetime.fromtimestamp(x["time"] / 1000, timezone.utc), _f(x.get("fundingRate")), _f(x.get("premium"))))
            if len(j) < 400 or not new:
                break
            t0 = max(x["time"] for x in j) + 1
        out.sort(key=lambda r: r[0])
        return out

    def asset_contexts(self):
        """{symbol: {"funding", "premium", "oi_usd", "mark"}} right now, for every Hyperliquid perp we can map."""
        j = self._info({"type": "metaAndAssetCtxs"})
        out = {}
        try:
            meta, ctxs = j[0], j[1]
            for a, c in zip(meta["universe"], ctxs):
                sym = sm.symbol_for(a.get("name"))
                mark = _f(c.get("markPx"))
                if sym and mark:
                    out[sym] = {"funding": _f(c.get("funding")), "premium": _f(c.get("premium")),
                                "oi_usd": (_f(c.get("openInterest")) or 0) * mark, "mark": mark}
        except (TypeError, KeyError, IndexError):
            return {}
        return out

    def stocks(self, period="6mo", now=None):
        """{key: [(bar start, open, close)]} hourly, regular US session, from Yahoo Finance. Missing keys on failure.
        Only finished bars: Yahoo also sends the hour still forming, whose close would be used as final until the next
        refresh, which the past-price test never sees (idea panel 2026-12-09/10)."""
        out = {}
        now = now or datetime.now(timezone.utc)
        for k, ticker in STOCKS.items():
            for attempt in range(3):
                try:
                    r = self.s.get(YAHOO_URL.format(ticker), params={"interval": "1h", "range": period},
                                   headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
                    if r.status_code == 200:
                        res = r.json()["chart"]["result"][0]
                        q = res["indicators"]["quote"][0]
                        out[k] = [(datetime.fromtimestamp(t, timezone.utc), o, c)
                                  for t, o, c in zip(res.get("timestamp") or [], q.get("open") or [], q.get("close") or [])
                                  if c is not None and datetime.fromtimestamp(t, timezone.utc) + timedelta(hours=1) <= now]
                        break
                except (requests.RequestException, ValueError, KeyError, TypeError, IndexError):
                    pass
                time.sleep(2 * (attempt + 1))
        return out

    def fear_greed(self):
        """[(date "YYYY-MM-DD", value)] oldest first."""
        for attempt in range(3):
            try:
                r = self.s.get(FNG_URL, params={"limit": 0, "format": "json"}, timeout=30)
                if r.status_code == 200:
                    rows = [(datetime.fromtimestamp(int(x["timestamp"]), timezone.utc).date().isoformat(), int(x["value"]))
                            for x in r.json().get("data", [])]
                    return sorted(rows)
            except (requests.RequestException, ValueError, KeyError, TypeError):
                pass
            time.sleep(3 * (attempt + 1))
        return []


class Stocks:
    """Hourly stock bars -> each finished bar's change vs the previous session's close."""

    def __init__(self, bars):
        self.d = {}
        for k, rows in (bars or {}).items():
            rows = sorted(r for r in rows if r[2] is not None)
            if not rows:
                continue
            ends, ref, close, opn = [], [], [], []
            prev_close, day, last = None, None, None
            for t, o, c in rows:
                d = t.astimezone(ET).date()
                if d != day:
                    prev_close, day = last, d
                last = c
                ends.append(t + timedelta(hours=1))      # a bar is known once its hour is over
                ref.append(prev_close)
                close.append(c)
                opn.append(o)
            self.d[k] = (ends, ref, close, opn)

    def at(self, now):
        out = dict.fromkeys(STOCK_KEYS)
        for k, (ends, ref, close, opn) in self.d.items():
            i = bisect.bisect_right(ends, now) - 1
            if i < 0 or now - ends[i] > timedelta(days=4):
                continue
            if ref[i]:
                out[k + "_day"] = close[i] / ref[i] - 1
            if k == "spx" and now - ends[i] <= timedelta(minutes=75) and opn[i]:
                out["spx_1h"] = close[i] / opn[i] - 1
        return out


class Timeline:
    """Answers ctx(symbol, moment) from stored history. Build once, ask many times."""

    def __init__(self, funding=None, fng=None, daily=None, oi=None, stocks=None, oih=None):
        self.stocks = Stocks(stocks)
        self.oih = {s: v for s, v in (oih or {}).items() if v}
        self.oiht = {s: [r[0] for r in v] for s, v in self.oih.items()}
        self.funding = {s: v for s, v in (funding or {}).items() if v}
        self.ft = {s: [r[0] for r in v] for s, v in self.funding.items()}
        self.fng = fng or []
        self.fng_d = [d for d, _ in self.fng]
        self.oi = {s: v for s, v in (oi or {}).items() if v}
        self.oit = {s: [r[0] for r in v] for s, v in self.oi.items()}
        self.daily = {}                                    # sym -> (day starts, per-day derived numbers)
        for s, bars in (daily or {}).items():
            bars = sorted(bars, key=lambda b: b["t"])
            days = [datetime.fromisoformat(b["t"].replace("Z", "+00:00")) for b in bars]
            c = [b["c"] for b in bars]
            der = []
            for i in range(len(bars)):
                d = {}
                if i >= 3 and c[i - 3]:
                    d["ret3"] = c[i] / c[i - 3] - 1
                if i >= 7 and c[i - 7]:
                    d["ret7"] = c[i] / c[i - 7] - 1
                if i >= 30 and c[i - 30]:
                    d["ret30"] = c[i] / c[i - 30] - 1
                if i >= 49:
                    ma = sum(c[i - 49:i + 1]) / 50
                    d["ma50"] = c[i] / ma - 1 if ma else None
                if i >= 20:
                    hi = max(b["h"] for b in bars[i - 20:i])
                    lo = min(b["l"] for b in bars[i - 20:i])
                    d["dhigh20"] = c[i] / hi - 1 if hi else None
                    d["dlow20"] = c[i] / lo - 1 if lo else None
                if i >= 31:
                    moves = [abs(c[k] / c[k - 1] - 1) for k in range(i - 29, i + 1) if c[k - 1]]
                    recent = [abs(c[k] / c[k - 1] - 1) for k in range(i - 2, i + 1) if c[k - 1]]
                    base = sum(moves) / len(moves) if moves else 0
                    d["vol_d"] = (sum(recent) / len(recent)) / base if base and recent else None
                der.append(d)
            self.daily[s] = (days, der)
        # rank by 7-day change among our coins, per day
        self.rank = {}
        by_day = {}
        for s, (days, der) in self.daily.items():
            for dt, d in zip(days, der):
                if d.get("ret7") is not None:
                    by_day.setdefault(dt, []).append((d["ret7"], s))
        for dt, rows in by_day.items():
            rows.sort()
            n = len(rows)
            for i, (_, s) in enumerate(rows):
                self.rank[(s, dt)] = i / (n - 1) if n > 1 else 0.5

    def _day(self, s, now):
        """Derived numbers of the last finished day before `now`."""
        if s not in self.daily:
            return None, {}
        days, der = self.daily[s]
        i = bisect.bisect_right(days, now - timedelta(days=1)) - 1
        return (days[i], der[i]) if i >= 0 else (None, {})

    def ctx(self, s, now):
        out = dict.fromkeys(KEYS)
        if s in self.funding:
            i = bisect.bisect_right(self.ft[s], now) - 1
            if i >= 0 and now - self.ft[s][i] <= timedelta(hours=3):
                out["funding"], out["premium"] = self.funding[s][i][1], self.funding[s][i][2]
        if s in self.oi:
            i = bisect.bisect_right(self.oit[s], now) - 1
            j = bisect.bisect_right(self.oit[s], now - timedelta(hours=1)) - 1
            if i >= 0 and j >= 0 and i != j and self.oi[s][j][1]:
                out["oi_chg"] = self.oi[s][i][1] / self.oi[s][j][1] - 1
        hist, times = (self.oih.get(s), self.oiht.get(s)) if s in self.oih else (self.oi.get(s), self.oit.get(s))
        if hist:
            i = bisect.bisect_right(times, now) - 1
            if i >= 0 and now - times[i] <= timedelta(hours=3) and hist[i][1]:
                for k, h in (("oi_2h", 2), ("oi_24h", 24)):
                    j = bisect.bisect_right(times, now - timedelta(hours=h)) - 1
                    if j >= 0 and j != i and hist[j][1] and times[i] - times[j] <= timedelta(hours=h + 3):
                        out[k] = hist[i][1] / hist[j][1] - 1
        if self.fng:
            i = bisect.bisect_right(self.fng_d, now.date().isoformat()) - 1
            if i >= 0:
                out["fng"] = float(self.fng[i][1])
        day, d = self._day(s, now)
        for k in ("ret3", "ret7", "ret30", "ma50", "dhigh20", "dlow20", "vol_d"):
            out[k] = d.get(k)
        if day is not None:
            out["rank7"] = self.rank.get((s, day))
        _, b = self._day("BTC/USD", now)
        out["btc_regime"] = b.get("ma50")
        out.update(self.stocks.at(now))
        return out


def build(symbols, market, src=None, days=99, now=None, log=print, stock_period="6mo"):
    """History for the daily job: funding (Hyperliquid), Fear & Greed, 400 days of daily candles (Coinbase)."""
    src = src or Sources()
    now = now or datetime.now(timezone.utc)
    from bot.lab import cache
    funding = {}
    start = now - timedelta(days=days)
    for s in symbols:
        try:
            have = [(datetime.fromisoformat(t), r, pr) for t, r, pr in (cache.load("funding", s) or [])]
            have = [x for x in have if x[0] >= start]
            since = have[-1][0] + timedelta(seconds=1) if have and have[0][0] <= start + timedelta(days=1) else start
            if since == start:
                have = []
            got = have + src.funding_history(s, since, now)
            funding[s] = got
            cache.save("funding", s, [(t.isoformat(), r, pr) for t, r, pr in got])
        except Exception as e:              # noqa: BLE001
            log(f"context: funding for {s} failed: {e}")
    fng = src.fear_greed()
    daily = market.bars(symbols, "1Day", now - timedelta(days=days + 310), now)
    stocks = src.stocks(stock_period)
    oih = {}
    try:
        from bot.lab import oi
        oih = oi.fetch(symbols, now - timedelta(days=days), now, log=log)
    except Exception as e:                  # noqa: BLE001 - the lab runs without it
        log(f"context: open-interest history failed: {e}")
    log(f"context: funding for {sum(1 for v in funding.values() if v)} coins, {len(fng)} Fear & Greed days, "
        f"daily candles for {sum(1 for v in daily.values() if v)} coins, "
        f"stock market: {', '.join(f'{k} {len(v)}h' for k, v in stocks.items()) or 'none'}")
    return Timeline(funding, fng, daily, stocks=stocks, oih=oih)


def snapshot(tl, symbols, now, live=None):
    """Latest context per coin for the dashboard."""
    rows = {s: tl.ctx(s, now) for s in symbols}
    if live:
        for s, v in live.items():
            if s in rows:
                rows[s].update(funding_now=v.get("funding"), premium_now=v.get("premium"), oi_usd=v.get("oi_usd"))
    btc = rows.get("BTC/USD", {}).get("btc_regime")
    st = tl.stocks.at(now)
    ends = (tl.stocks.d.get("spx") or ([],))[0]
    return {"at": now.isoformat(), "regime": regime(btc), "btc_regime": btc,
            "stocks": {**st, "open": bool(st.get("spx_1h") is not None), "as_of": ends[-1].isoformat() if ends else None},
            "fng": next((r["fng"] for r in rows.values() if r.get("fng") is not None), None), "coins": rows}


def merge_stocks(old, new):
    """Hourly stock bars by key, merged by bar start (newer fetch wins), oldest first."""
    out = dict(old or {})
    for k, rows in (new or {}).items():
        by = {r[0]: r for r in out.get(k) or []}
        by.update({r[0]: r for r in rows})
        out[k] = [by[t] for t in sorted(by)]
    return out


class Collector:
    """Lab service (server): keeps the Timeline fresh. Every 5 min: open interest and live funding for all coins;
    every hour: settled funding history, Fear & Greed and daily candles. Writes lab/live/context.json."""

    def __init__(self, folder, symbols_fn, market, src=None, log=print):
        self.path = Path(folder) / "context.json"
        self.symbols_fn, self.market, self.src, self.log = symbols_fn, market, src or Sources(), log
        self.lock = threading.Lock()
        self.tl, self.live, self.oi = None, {}, {}
        self._hist = {"funding": {}, "fng": [], "daily": {}, "stocks": {}, "at": None}

    def refresh_hourly(self, now):
        syms = self.symbols_fn()
        h = self._hist
        for s in syms:
            have = h["funding"].get(s) or []
            start = have[-1][0] + timedelta(seconds=1) if have else now - timedelta(days=3)
            new = self.src.funding_history(s, start, now)
            h["funding"][s] = (have + new)[-200:]
        h["fng"] = self.src.fear_greed() or h["fng"]
        h["daily"] = self.market.bars(syms, "1Day", now - timedelta(days=400), now) or h["daily"]
        h["stocks"] = merge_stocks(h["stocks"], self.src.stocks("1mo", now))
        h["at"] = now

    def refresh_stocks(self, now):
        """While the US market is open, fetch the last days' finished hourly bars every 5 minutes, so a new hour's bar
        is known within minutes of closing (it used to wait for the hourly refresh, up to an hour)."""
        from zoneinfo import ZoneInfo
        from bot.lab.signals import nyse_open_day
        et = now.astimezone(ZoneInfo("America/New_York"))
        if not nyse_open_day(et.date()) or not (9 * 60 + 30 <= et.hour * 60 + et.minute <= 16 * 60 + 35):
            return False
        self._hist["stocks"] = merge_stocks(self._hist["stocks"], self.src.stocks("5d", now))
        return True

    def refresh_live(self, now):
        live = self.src.asset_contexts()
        if live:
            self.live = live
            for s, v in live.items():
                self.oi[s] = ([r for r in self.oi.get(s, []) if now - r[0] <= timedelta(hours=26)] + [(now, v["oi_usd"])])

    def rebuild(self, now):
        h = self._hist
        tl = Timeline(h["funding"], h["fng"], h["daily"], self.oi, h["stocks"])
        with self.lock:
            self.tl = tl
        snap = snapshot(tl, self.symbols_fn(), now, self.live)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(snap, default=str))
        tmp.replace(self.path)

    def timeline(self):
        with self.lock:
            return self.tl

    def run(self):
        while True:
            now = datetime.now(timezone.utc)
            try:
                if not self._hist["at"] or now - self._hist["at"] >= timedelta(hours=1):
                    self.refresh_hourly(now)
                else:
                    self.refresh_stocks(now)
                self.refresh_live(now)
                self.rebuild(now)
            except Exception as e:          # noqa: BLE001
                self.log(f"context refresh failed: {e}")
            time.sleep(300)

    def start(self):
        threading.Thread(target=self.run, daemon=True, name="context").start()
        return self
