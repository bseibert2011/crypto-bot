from bot.lab import montecarlo as mc


def test_real_edge_scores_high_and_coin_flip_scores_about_half():
    edge = [0.04, -0.02] * 30                       # wins twice what it loses, half the time
    s = mc.stress(edge, 0.4)
    assert s["chance_profit_pct"] > 90 and s["bad_case_pct"] > -5 and s["median_pct"] > 10
    flat = [0.03, -0.03] * 30
    s2 = mc.stress(flat, 0.4)
    assert 30 < s2["chance_profit_pct"] < 60 and s2["bad_case_pct"] < s["bad_case_pct"]
    assert s2["bad_drawdown_pct"] <= s2["median_drawdown_pct"] <= 0 and s2["bad_losing_streak"] >= s2["median_losing_streak"]


def test_needs_enough_trades_and_is_repeatable():
    assert mc.stress([0.01] * 10, 0.4) is None
    r = [0.05, -0.02, 0.01, -0.03] * 10
    assert mc.stress(r, 0.4) == mc.stress(r, 0.4)


def test_reads_closed_trades_long_and_short():
    tr = [{"side": "buy"}] + [{"side": "sell", "pnl_pct": 0.02}] * 15 + [{"side": "cover", "pnl_pct": -0.01}] * 10
    s = mc.from_trades(tr, 0.33)
    assert s["trades"] == 25 and s["chance_profit_pct"] > 80


def test_past_test_includes_the_stress_test():
    from bot.lab import backtest
    from tests.test_core import P
    from tests.test_lab import walk
    n = 288 * 16
    m = {"BTC/USD": walk(n, 1, 60000), "DOGE/USD": walk(n, 2, pump_every=150), "SOL/USD": walk(n, 4, 150)}
    out = backtest.run_backtest(m, P, variants=[{"id": "R", "name": "r", "family": "random", "check_every": 5, "set": {"rand_pct": 0.5, "max_positions": 3, "position_pct": 0.33}}])
    r = out["results"][0]
    assert r["closed"] >= mc.MIN_TRADES and r["stress"]["sims"] == mc.SIMS
