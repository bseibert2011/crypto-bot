import random
from datetime import datetime, timedelta, timezone

from bot.lab import scorecard

T0 = datetime(2026, 1, 1, tzinfo=timezone.utc)


def _hours(n):
    return [T0 + timedelta(hours=i) for i in range(n)]


def _curve(daily, start=10000.0):
    """Hourly account values that move by `daily[i]` over day i."""
    vals, v = [], start
    for r in daily:
        step = (1 + r) ** (1 / 24)
        for _ in range(24):
            v *= step
            vals.append(v)
    return vals


def test_steady_winner_scores_well():
    rnd = random.Random(1)
    daily = [0.004 + rnd.gauss(0, 0.005) for _ in range(90)]
    vals = _curve(daily)
    s = scorecard.one(vals, _hours(len(vals)), None, [0.01 + rnd.gauss(0, 0.01) for _ in range(60)], 10000.0)
    assert s["sharpe"] > 3 and s["good_days_pct"] > 60 and s["t_stat"] > 3
    assert s["worst_day_pct"] < 0 and s["n_days"] >= 85


def test_bitcoin_follower_shows_beta_not_alpha():
    rnd = random.Random(2)
    btc_daily = [rnd.gauss(0.002, 0.03) for _ in range(90)]
    btc = _curve(btc_daily, 50000.0)
    vals = _curve([-r for r in btc_daily])          # a plain Bitcoin short
    s = scorecard.one(vals, _hours(len(vals)), btc, [], 10000.0)
    assert s["beta_btc"] < -0.9 and s["corr_btc"] < -0.95
    assert abs(s["alpha_month_pct"]) < 1.0


def test_deflated_sharpe_punishes_the_luckiest_of_many_tries():
    rnd = random.Random(3)
    cards = []
    for _ in range(200):                              # 200 strategies with no edge at all
        vals = _curve([rnd.gauss(0, 0.01) for _ in range(90)])
        cards.append(scorecard.one(vals, _hours(len(vals)), None, [], 10000.0))
    scorecard.deflate(cards)
    best = max(cards, key=lambda c: c["sharpe"])
    assert best["sharpe"] > 2                         # looks great on its own...
    assert best["deflated_sharpe"] < 0.95             # ...but not after counting the tries
    assert best["tries"] == 200


def test_too_short_gives_nothing():
    assert scorecard.one([10000.0] * 10, _hours(10), None, [], 10000.0) == {}


def test_drawdown_duration():
    vals = _curve([0.01] * 5 + [-0.01] * 10 + [0.0] * 20 + [0.03] * 10)
    s = scorecard.one(vals, _hours(len(vals)), None, [], 10000.0)
    assert 25 <= s["longest_dd_days"] <= 40


def test_evidence_grades():
    assert scorecard.t_stat([0.01] * 3) is None
    assert scorecard.evidence(None) == "too few trades"
    assert scorecard.evidence(3.2) == "strong" and scorecard.evidence(2.1) == "fair"
    assert scorecard.evidence(1.0) == "weak" and scorecard.evidence(-0.5) == "none"
