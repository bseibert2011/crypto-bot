"""The big-firm scorecard (Brandon, 2026-12-09, from "how would a Wall Street firm test strategies?"): the numbers
professional desks look at before a strategy gets real money, computed from each strategy's hour-by-hour account value
in the past test.

  sharpe          return per unit of day-to-day swings, per year (after costs). Above ~1 is good; above ~2 in a
                  backtest is suspicious (usually overfitting)
  sortino         the same counting only the down days
  t_stat          how sure we are that the average trade isn't zero: average / spread * sqrt(trades). Firms want 3+
  deflated_sharpe chance the Sharpe is real after correcting for how many strategies we tried (Bailey & Lopez de
                  Prado). Trying ~200 strategies a day makes the best one partly luck; this corrects for it. 0.95+ = real
  beta_btc        how much the strategy just follows Bitcoin (1 = moves like Bitcoin, -1 = like a Bitcoin short, 0 =
                  its own thing). A short strategy with beta -1 is mostly "the market fell", not an edge
  alpha_month     return per month NOT explained by Bitcoin's moves
  good_days/weeks share of days / weeks that made money; worst_day / worst_week; longest_dd_days = longest time
                  below a previous high
"""
import math
from datetime import timedelta
from statistics import NormalDist

N = NormalDist()
EULER = 0.5772156649


def _daily(values, times):
    """Account value at the end of each UTC day -> daily returns."""
    by = {}
    for t, v in zip(times, values):
        by[t.date()] = v
    days = sorted(by)
    vals = [by[d] for d in days]
    return days, [vals[i] / vals[i - 1] - 1 for i in range(1, len(vals)) if vals[i - 1]]


def _moments(xs):
    n = len(xs)
    m = sum(xs) / n
    var = sum((x - m) ** 2 for x in xs) / (n - 1) if n > 1 else 0.0
    sd = math.sqrt(var)
    if not sd:
        return m, 0.0, 0.0, 3.0
    skew = sum((x - m) ** 3 for x in xs) / n / sd ** 3
    kurt = sum((x - m) ** 4 for x in xs) / n / sd ** 4
    return m, sd, skew, kurt


def t_stat(returns):
    """How sure we are the average trade isn't zero: average / spread * sqrt(trades). None under 5 trades."""
    tr = [x for x in returns if x is not None]
    if len(tr) < 5:
        return None
    m, sd, _, _ = _moments(tr)
    return round(m / sd * math.sqrt(len(tr)), 2) if sd else None


def evidence(t):
    """A grade, not a pass/fail line (2026-12-09, after Grok's pushback and a check of our sample sizes: a hard t-stat 3
    or deflated Sharpe 0.95 on 90 days fails even a strategy with a real Sharpe of 3, every time)."""
    if t is None:
        return "too few trades"
    return "strong" if t >= 3 else "fair" if t >= 2 else "weak" if t > 0 else "none"


def one(values, times, btc_values, trade_returns, start):
    """Scorecard of one strategy. values/btc_values: hourly account value / Bitcoin price at `times`."""
    out = {}
    if len(values) < 48 or not times:
        return out
    days, r = _daily([start] + values, [times[0] - timedelta(days=1)] + times)
    if len(r) < 10:
        return out
    m, sd, skew, kurt = _moments(r)
    down = [x for x in r if x < 0]
    dsd = math.sqrt(sum(x * x for x in down) / len(r)) if down else 0.0
    out["sharpe"] = round(m / sd * math.sqrt(365), 2) if sd else None
    out["sharpe_daily"] = round(m / sd, 5) if sd else 0.0
    out["sortino"] = round(m / dsd * math.sqrt(365), 2) if dsd else None
    out["skew"], out["kurt"], out["n_days"] = round(skew, 2), round(kurt, 2), len(r)
    out["good_days_pct"] = round(sum(1 for x in r if x > 0) / len(r) * 100, 1)
    weeks = [math.prod(1 + x for x in r[i:i + 7]) - 1 for i in range(0, len(r) - 6, 7)]
    if weeks:
        out["good_weeks_pct"] = round(sum(1 for x in weeks if x > 0) / len(weeks) * 100, 1)
        out["worst_week_pct"] = round(min(weeks) * 100, 2)
    out["worst_day_pct"] = round(min(r) * 100, 2)
    peak, since, longest = start, 0, 0
    for v in [start] + values:
        if v >= peak:
            peak, since = v, 0
        else:
            since += 1
        longest = max(longest, since)
    out["longest_dd_days"] = round(longest / 24, 1)
    out["t_stat"] = t_stat(trade_returns)
    if btc_values and len(btc_values) == len(values):
        _, b = _daily([btc_values[0]] + btc_values, [times[0] - timedelta(days=1)] + times)
        k = min(len(b), len(r))
        x, y = b[-k:], r[-k:]
        mx, my = sum(x) / k, sum(y) / k
        vx = sum((a - mx) ** 2 for a in x)
        vy = sum((a - my) ** 2 for a in y)
        cov = sum((a - mx) * (c - my) for a, c in zip(x, y))
        if vx:
            beta = cov / vx
            out["beta_btc"] = round(beta, 2)
            out["corr_btc"] = round(cov / math.sqrt(vx * vy), 2) if vy else None
            out["alpha_month_pct"] = round((my - beta * mx) * 30 * 100, 2)
    return out


def deflate(cards):
    """Adds deflated_sharpe to every card: the chance its Sharpe beats the best one expected by luck among this many
    tries (Bailey & Lopez de Prado 2014)."""
    srs = [c["sharpe_daily"] for c in cards if c.get("sharpe_daily") is not None and c.get("n_days")]
    n = len(srs)
    if n < 2:
        return
    mean = sum(srs) / n
    var = sum((s - mean) ** 2 for s in srs) / (n - 1)
    sr0 = math.sqrt(var) * ((1 - EULER) * N.inv_cdf(1 - 1 / n) + EULER * N.inv_cdf(1 - 1 / (n * math.e)))
    for c in cards:
        sr, t = c.get("sharpe_daily"), c.get("n_days")
        if sr is None or not t:
            continue
        den = 1 - c["skew"] * sr + (c["kurt"] - 1) / 4 * sr * sr
        if den <= 0:
            continue
        c["deflated_sharpe"] = round(N.cdf((sr - sr0) * math.sqrt(t - 1) / math.sqrt(den)), 3)
        c["tries"] = n


def section(results, top=20):
    rows = [r for r in results if r.get("score")]
    if not rows:
        return []
    rows.sort(key=lambda r: -(r["score"].get("deflated_sharpe") or 0))
    f = lambda v, s="": "—" if v is None else f"{v}{s}"
    out = ["## Big-firm scorecard", "",
           "What professional desks check before real money (bot/lab/scorecard.py). These are evidence grades, not pass/fail "
           "lines: on 90 days even a genuinely good strategy can't reach the firms' bars, so the hard tests are the unseen "
           "periods of the 2-year check (where this t-stat is graded again on far more trades). Sharpe: return per unit of swings per "
           "year, after costs (above ~2 in a past test is suspicious). t-stat: how sure the average trade isn't zero "
           "(firms want 3+). Real after luck: the chance the Sharpe is real after correcting for how many strategies were "
           f"tried today ({rows[0]['score'].get('tries', '?')}); 0.95+ counts. Beta: how much it just follows Bitcoin "
           "(-1 = it's mostly a Bitcoin short). Alpha: profit a month not explained by Bitcoin.", "",
           "| Strategy | Sharpe | Sortino | t-stat | Real after luck | Beta to BTC | Alpha / month | Good days | Good weeks | Worst day | Worst week | Longest below peak |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows[:top] + [r for r in rows[top:] if r["id"] in ("A", "Y", "Z")]:
        s = r["score"]
        out.append(f"| {r['id']}. {r['name'][:55]} | {f(s.get('sharpe'))} | {f(s.get('sortino'))} | {f(s.get('t_stat'))} | "
                   f"{f(s.get('deflated_sharpe'))} | {f(s.get('beta_btc'))} | {f(s.get('alpha_month_pct'), '%')} | "
                   f"{f(s.get('good_days_pct'), '%')} | {f(s.get('good_weeks_pct'), '%')} | {f(s.get('worst_day_pct'), '%')} | "
                   f"{f(s.get('worst_week_pct'), '%')} | {f(s.get('longest_dd_days'), ' days')} |")
    return out + [""]
