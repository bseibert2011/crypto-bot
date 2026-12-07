from datetime import datetime, timedelta, timezone

from bot import afterexit as ax

T = datetime(2026, 12, 7, 12, 0, tzinfo=timezone.utc)
SELL = {"ts": T.isoformat(), "symbol": "DOGE/USD", "side": "sell", "price": 1.0, "entry": 1.05, "first_stop": 0.9975,
        "reason": "trail"}                                     # first stop 5% under entry: R = 5%


def c(i, h, l, close=None, step=15):
    return {"t": (T + timedelta(minutes=step * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": 1.0, "h": h, "l": l,
            "c": close if close is not None else (h + l) / 2}


DONE = T + timedelta(hours=25)


def test_rise_first_means_sold_too_early():
    r = ax.judge(SELL, [c(1, 1.02, 0.99), c(2, 1.06, 1.0), c(3, 1.0, 0.90)], DONE)
    assert r["verdict"] == ax.TOO_EARLY and r["missed_pct"] == 6.0 and r["r_pct"] == 5.0


def test_drop_first_means_good_exit_even_if_it_rises_later():
    # Brandon's caveat: it went up later, but it would have hit the stop first
    r = ax.judge(SELL, [c(1, 1.01, 0.94), c(2, 1.20, 1.0)], DONE)
    assert r["verdict"] == ax.GOOD and r["missed_pct"] == 20.0 and r["dodged_pct"] == -6.0


def test_both_in_one_candle_counts_as_drop_first():
    assert ax.judge(SELL, [c(1, 1.07, 0.94)], DONE)["verdict"] == ax.GOOD


def test_quiet_day_is_about_right_and_unfinished_day_is_watching():
    quiet = [c(i, 1.02, 0.98) for i in range(1, 90)]
    assert ax.judge(SELL, quiet, DONE)["verdict"] == ax.ABOUT_RIGHT
    r = ax.judge(SELL, quiet[:8], T + timedelta(hours=2))
    assert r["verdict"] == ax.WATCHING and not r["done"] and r["watched_hours"] == 2.0


def test_candles_before_the_sale_or_after_24h_are_ignored():
    r = ax.judge(SELL, [c(-1, 1.5, 0.5), c(100, 1.5, 0.5), c(1, 1.01, 0.99)], DONE)
    assert r["verdict"] == ax.ABOUT_RIGHT and r["missed_pct"] == 1.0


def test_risk_is_kept_in_a_sensible_range():
    assert ax.risk_pct({"entry": 1, "first_stop": 0.999}) == ax.R_MIN
    assert ax.risk_pct({"entry": 1, "first_stop": 0.5}) == ax.R_MAX
    assert ax.risk_pct({}) == ax.R_DEFAULT


class Bars:
    def __init__(self, bars):
        self.b, self.calls = bars, 0

    def bars(self, symbols, tf, start, now):
        self.calls += 1
        return {s: self.b for s in symbols}


def test_update_rechecks_until_24h_then_keeps_the_verdict(tmp_path):
    path = tmp_path / "after_exit.csv"
    data = Bars([c(1, 1.02, 0.99)])
    assert ax.update(path, [SELL, {**SELL, "side": "buy"}], data, T + timedelta(hours=1)) == 1
    assert ax.read(path)[0]["verdict"] == ax.WATCHING
    data.b = data.b + [c(5, 1.08, 1.0)]
    ax.update(path, [SELL], data, DONE)
    row = ax.read(path)[0]
    assert row["verdict"] == ax.TOO_EARLY and row["done"] == "True"
    assert ax.update(path, [SELL], data, DONE + timedelta(hours=1)) == 0 and data.calls == 2   # finished: left alone
    s = ax.summarize(ax.read(path))
    assert s["judged"] == 1 and s["too_early_pct"] == 100.0 and s["avg_missed_when_early_pct"] == 8.0


def test_lab_sales_are_kept_apart_by_strategy(tmp_path):
    path = tmp_path / "a.csv"
    ax.update(path, [{**SELL, "strategy": "A"}, {**SELL, "strategy": "B"}], Bars([c(1, 1.06, 1.0)]), DONE)
    assert sorted(r["strategy"] for r in ax.read(path)) == ["A", "B"]


def test_contest_cycle_records_sales_and_survives_tracker_errors(tmp_path, monkeypatch):
    from bot import run
    from tests.test_core import P
    from tests.test_live import Quotes, open_doge
    now, stop = open_doge(tmp_path, monkeypatch)
    from bot import live
    live.check_stops(now + timedelta(minutes=3), Quotes(stop * 0.99, stop), P)
    from tests.test_cycle import FakeData
    run.cycle(now + timedelta(minutes=15), FakeData({}), P)
    rows = ax.read(tmp_path / "data" / "after_exit.csv")
    assert len(rows) == 1 and rows[0]["symbol"] == "DOGE/USD"

    def boom(*a, **k):
        raise RuntimeError("price feed down")
    monkeypatch.setattr(ax, "update", boom)
    summary, _ = run.cycle(now + timedelta(minutes=30), FakeData({}), P)
    assert "error" not in summary
