"""Bitcoin's move taken out of each trade: does picking the coin add anything, or is it just the market's direction?
Ideas P12100102 (shorts, 2-year check) and P12120101 (momentum longs, deep check); formula frozen 2026-12-10/12 before
any hedged number was seen (lab/panel/ideas.json):

    hedged % = trade % - side x beta x BTC % over the same hold - 0.2% x beta

  side: +1 for a long, -1 for a short (a short adds beta x Bitcoin's move). 0.2% x beta: the cost of the Bitcoin leg.
  beta: the coin's 30-day beta to Bitcoin from daily returns of the days BEFORE the entry day only (20+ returns, else
  1.0), clipped to 0.5-1.5. Bitcoin's own move: from the close of the last 15-minute candle finished at entry to the one
  finished at exit.

Bitcoin's own trades are left out: hedged with itself at beta 1 only the leg's cost would remain.
Computed after the fact from the trades a check already holds in memory (coin, exit time, hours held, result after
costs) and the 15-minute candles it already loaded; only per-strategy summaries are saved.
"""
import bisect
from datetime import date, timedelta

from bot.lab.engine import iso, parse

BTC = "BTC/USD"
LEG_COST = 0.2               # % per trade, times beta
BETA_DAYS = 30
BETA_MIN = 20
BETA_LO, BETA_HI = 0.5, 1.5
STEP = timedelta(minutes=15)


class Prices:
    """15-minute candles per coin: Bitcoin's price at a moment, and each coin's beta to Bitcoin before a day."""

    def __init__(self, bars, step=STEP):
        self.step = step
        btc = bars.get(BTC) or []
        self.bt, self.bc = [x["t"] for x in btc], [x["c"] for x in btc]
        self.daily = {}                    # coin -> {day: close of the day's last candle}
        for s, v in bars.items():
            d = {}
            for x in v:
                d[x["t"][:10]] = x["c"]
            self.daily[s] = d
        self._beta = {}

    def btc_at(self, when):
        """Close of Bitcoin's last candle finished at `when` (None if none)."""
        j = bisect.bisect_right(self.bt, iso(when - self.step)) - 1
        return self.bc[j] if j >= 0 else None

    def _returns(self, sym, day):
        d = self.daily.get(sym) or {}
        out = {}
        for k in range(1, BETA_DAYS + 1):            # the 30 days before the entry day
            a, b = (day - timedelta(days=k)).isoformat(), (day - timedelta(days=k + 1)).isoformat()
            if a in d and b in d and d[b]:
                out[a] = d[a] / d[b] - 1
        return out

    def beta(self, sym, day):
        """The coin's beta to Bitcoin over the BETA_DAYS days before `day` (a date), clipped; 1.0 with fewer than
        BETA_MIN daily returns on both."""
        key = (sym, day)
        if key not in self._beta:
            x, y = self._returns(sym, day), self._returns(BTC, day)
            both = [(x[k], y[k]) for k in x if k in y]
            b = 1.0
            if len(both) >= BETA_MIN:
                mx, my = sum(a for a, _ in both) / len(both), sum(c for _, c in both) / len(both)
                var = sum((c - my) ** 2 for _, c in both)
                if var > 0:
                    b = sum((a - mx) * (c - my) for a, c in both) / var
            self._beta[key] = min(BETA_HI, max(BETA_LO, b))
        return self._beta[key]


def rows(trades, prices):
    """One row per closed trade (Bitcoin's own trades left out): {"day" (UTC entry day), "pct", "btc_pct", "beta",
    "hedged"}, all in %."""
    out = []
    for t in trades:
        if t.get("side") not in ("sell", "cover") or t.get("pnl_pct") is None or t.get("symbol") == BTC:
            continue
        t1 = parse(t["ts"])
        t0 = t1 - timedelta(hours=float(t.get("held_hours") or 0))
        t0 = (t0 + timedelta(seconds=30)).replace(second=0, microsecond=0)     # held_hours is rounded to 36 seconds
        b0, b1 = prices.btc_at(t0), prices.btc_at(t1)
        if not b0 or not b1:
            continue
        side = -1 if t["side"] == "cover" else 1
        beta = prices.beta(t["symbol"], date(t0.year, t0.month, t0.day))
        pct, btc = t["pnl_pct"] * 100, (b1 / b0 - 1) * 100
        out.append({"day": t0.strftime("%Y-%m-%d"), "pct": pct, "btc_pct": btc, "beta": beta,
                    "hedged": pct - side * beta * btc - LEG_COST * beta})
    return out


def mean(rs, key="hedged"):
    return sum(r[key] for r in rs) / len(rs) if rs else None


def day_t(rs):
    """t-stat of the mean hedged % a trade, clustered by UTC entry day (trades opened the same day share the same
    market, so they are not independent): mean / sqrt(G/(G-1) x sum over days of (sum of deviations)^2 / n^2)."""
    n = len(rs)
    if n < 2:
        return None
    m = mean(rs)
    g = {}
    for r in rs:
        g[r["day"]] = g.get(r["day"], 0.0) + r["hedged"] - m
    if len(g) < 2:
        return None
    v = len(g) / (len(g) - 1) * sum(x * x for x in g.values()) / n ** 2
    return round(m / v ** 0.5, 2) if v > 0 else None


def summary(rs):
    """Per-strategy numbers to save (no per-trade rows)."""
    r2 = lambda x: None if x is None else round(x, 2)
    return {"n": len(rs), "hedged": r2(mean(rs)), "trade": r2(mean(rs, "pct")), "btc": r2(mean(rs, "btc_pct")),
            "beta": r2(mean(rs, "beta")), "t": day_t(rs)}


# ---------- P12100102 (shorts, 2-year check), frozen 2026-12-10
SHORT_WON = 3                # hedged mean > 0 in this many of the 4 periods


def short_verdict(periods, own, yard):
    """periods: hedged mean a trade per period (None: no trades); own / yard: hedged mean a trade over all periods of
    the strategy and of random shorts (SR). Passes if hedged makes money in 3 of 4 periods and beats SR hedged on
    average (over all its trades)."""
    won = sum(1 for p in periods if p is not None and p > 0)
    beat = own is not None and yard is not None and own > yard
    ok = won >= SHORT_WON and beat
    vs = "—" if own is None or yard is None else f"{own:+.2f}% vs {yard:+.2f}% a trade"
    return (f"{'passes' if ok else 'fails'}: hedged made money in {won} of {len(periods)} periods; "
            f"{'beats' if beat else 'does not beat'} random shorts hedged ({vs})")


# ---------- P12120101 (momentum longs, deep check), frozen 2026-12-12
JUDGED_YEARS = (2020, 2021, 2022, 2023, 2024)   # 2025-26 shown for information only (H48 and W121103 were picked there)
YEARS_WON = 4                # hedged mean > 0 in 4 of 5 years
YARD_EDGE = 0.30             # % a trade over hedged random longs held the same way (Y~H48) ...
YARD_MIN = 50                # ... in a year where Y~H48 made 50+ (hedged) trades; a year under that is not a beat
MIN_T = 2.7                  # day-clustered t (Bonferroni for ~12 momentum variants tried)
MIN_N = 500                  # trades over 2020-2024


def momentum_verdict(by_year, yard_by_year):
    """by_year / yard_by_year: {year: [rows]} of the try and of Y~H48. Judged on JUDGED_YEARS only. Returns (verdict
    text, numbers)."""
    yrs = JUDGED_YEARS
    m = {y: mean(by_year.get(y) or []) for y in yrs}
    ym = {y: mean(yard_by_year.get(y) or []) for y in yrs}
    yn = {y: len(yard_by_year.get(y) or []) for y in yrs}
    won = sum(1 for y in yrs if m[y] is not None and m[y] > 0)
    beat = sum(1 for y in yrs if m[y] is not None and ym[y] is not None and yn[y] >= YARD_MIN and m[y] - ym[y] >= YARD_EDGE)
    allr = [r for y in yrs for r in by_year.get(y) or []]
    traded = [y for y in yrs if m[y] is not None]
    best = max(traded, key=lambda y: m[y]) if traded else None
    rest = mean([r for y in yrs if y != best for r in by_year.get(y) or []])
    t, n = day_t(allr), len(allr)
    checks = [(won >= YEARS_WON, f"hedged > 0 in {won} of {len(yrs)} years (needs {YEARS_WON})"),
              (beat >= YEARS_WON, f"beats hedged Y~H48 by +{YARD_EDGE:.2f}%+ in {beat} of {len(yrs)} years (needs {YEARS_WON}; "
                                  f"a year where Y~H48 made under {YARD_MIN} trades is not a beat)"),
              (rest is not None and rest > 0, f"without its best year ({best}): "
                                              + ("—" if rest is None else f"{rest:+.2f}% a trade")),
              (t is not None and t >= MIN_T, f"day-clustered t {t} (needs {MIN_T})"),
              (n >= MIN_N, f"{n} trades (needs {MIN_N})")]
    ok = all(c for c, _ in checks)
    text = ("passes" if ok else "failed") + ": " + "; ".join(("" if c else "NOT ") + w for c, w in checks)
    return text, {"years_won": won, "years_beat": beat, "best_year": best,
                  "without_best": None if rest is None else round(rest, 2), "t": t, "n": n, "passed": ok}
