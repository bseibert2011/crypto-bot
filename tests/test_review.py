from datetime import datetime, timedelta, timezone

import pytest

from bot.lab import review

T1 = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)


def sale(price, mfe, mae, pnl, side="sell", entry=1.0, stop=0.9, held=10.0):
    return {"side": side, "entry": entry, "price": price, "first_stop": stop, "mfe": mfe, "mae": mae, "pnl": pnl,
            "ts": T1.isoformat(), "held_hours": held}


def test_bought_at_1_peaked_at_3_sold_at_1_50_is_sold_too_late():
    r = review.one(sale(1.5, 2.0, -0.02, 50))
    assert r["peak_pct"] == 200 and r["kept_pct"] == 50 and r["kept_of_peak_pct"] == 25 and r["sold_too_late"]
    assert not review.one(sale(2.6, 2.0, -0.02, 160))["sold_too_late"]


def test_heat_on_winners_and_losers_that_were_up():
    assert review.one(sale(1.2, 0.25, -0.08, 20))["winner_dipped"]                      # dipped 0.8R first
    assert review.one(sale(0.9, 0.12, -0.1, -10))["loser_was_up"]                      # was +1.2R, ended at the stop


def test_shorts_are_measured_in_their_direction():
    r = review.one(sale(0.8, 0.3, -0.05, 25, side="cover", entry=1.0, stop=1.1))
    assert r["kept_pct"] == pytest.approx(25) and r["peak_r"] == pytest.approx(3.0)


def test_hours_to_peak_and_summary():
    bars = [{"t": (T1 - timedelta(hours=10 - i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "h": 1 + (i == 3), "l": 1} for i in range(10)]
    assert review.hours_to_peak(sale(1.5, 1.0, 0, 5), bars) == 3.0
    s = review.summarize([review.one(sale(1.5, 2.0, -0.02, 50)), review.one(sale(0.9, 0.12, -0.1, -10)), None], [3.0, 1.0])
    assert s["reviewed"] == 2 and s["sold_too_late_pct"] == 100 and s["loser_was_up_pct"] == 50 and s["median_hours_to_peak"] == 3.0
