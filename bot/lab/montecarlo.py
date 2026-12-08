"""Stress test: how lucky or risky was a strategy's result?

Idea taken from LuxAlgo's strategy tester (Brandon, 2026-12-08). A 90-day result is one path out of many: the same
trades in a different order, or a slightly different mix of them, would have ended differently. So we redraw the
strategy's own trades 1,000 times (each draw picks trades at random from its real ones, as many as it really made)
and replay them on $500 with the strategy's bet size. That gives:
  - chance of ending with a profit,
  - the typical (median) result and a bad case (the worst 5%) and a good case (the best 5%),
  - the typical and bad-case worst drop from a high point (drawdown),
  - the typical and bad-case longest run of losing trades.
A strategy with a real edge shows a high chance of profit and a bad case that isn't a disaster.
"""
import random

SIMS = 1000
MIN_TRADES = 20


def _pct(sorted_vals, q):
    return sorted_vals[min(len(sorted_vals) - 1, max(0, int(q * len(sorted_vals))))]


def stress(trade_returns, bet_share, start=500.0, sims=SIMS, seed=7):
    """trade_returns: each closed trade's profit as a share of the money it put in (e.g. 0.03 = +3%).
    bet_share: the share of the account each trade puts in (position_pct)."""
    n = len(trade_returns)
    if n < MIN_TRADES:
        return None
    r = random.Random(seed)
    ends, dds, streaks = [], [], []
    for _ in range(sims):
        eq = peak = start
        worst = 0.0
        run = longest = 0
        for _ in range(n):
            x = trade_returns[r.randrange(n)]
            eq = max(eq * (1 + bet_share * x), 0.0)
            peak = max(peak, eq)
            worst = min(worst, eq / peak - 1 if peak else -1.0)
            run = run + 1 if x <= 0 else 0
            longest = max(longest, run)
        ends.append(eq / start - 1)
        dds.append(worst)
        streaks.append(longest)
    ends.sort()
    dds.sort()
    streaks.sort()
    return {"sims": sims, "trades": n,
            "chance_profit_pct": round(sum(1 for e in ends if e > 0) / sims * 100, 1),
            "median_pct": round(_pct(ends, 0.5) * 100, 1),
            "bad_case_pct": round(_pct(ends, 0.05) * 100, 1),
            "good_case_pct": round(_pct(ends, 0.95) * 100, 1),
            "median_drawdown_pct": round(_pct(dds, 0.5) * 100, 1),
            "bad_drawdown_pct": round(_pct(dds, 0.05) * 100, 1),
            "median_losing_streak": _pct(streaks, 0.5),
            "bad_losing_streak": _pct(streaks, 0.95)}


def from_trades(trades, bet_share, **kw):
    rets = [t["pnl_pct"] for t in trades if t.get("side") in ("sell", "cover") and t.get("pnl_pct") is not None]
    return stress(rets, bet_share, **kw)
