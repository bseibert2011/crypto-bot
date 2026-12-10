from datetime import datetime, timezone

from bot.lab import deepcheck as D


def _y(ret, n=20, own=0.5, rand=-0.5, btc=10.0):
    return {"ret": ret, "n": n, "own": own, "rand": rand, "btc": btc}


def test_years_are_calendar_years_and_skip_stubs():
    ys = D.years(datetime(2020, 1, 4, tzinfo=timezone.utc), datetime(2022, 1, 20, tzinfo=timezone.utc))
    assert [y for y, _, _ in ys] == [2020, 2021]


def test_lasts_when_it_wins_most_years_whatever_bitcoin_did():
    v = D.verdict([_y(5), _y(3, btc=-40), _y(-2), _y(8, btc=-10), _y(4)])
    assert v.startswith("lasts") and "2 of 2 years it fell" in v


def test_a_strategy_that_only_wins_when_bitcoin_falls_fits_some_markets_only():
    v = D.verdict([_y(-20, btc=80), _y(-15, btc=60), _y(12, btc=-50), _y(9, btc=-30), _y(-8, btc=40)])
    assert v.startswith("doesn't last") and "0 of 3 years Bitcoin rose" in v
    v = D.verdict([_y(20, btc=80), _y(-15, btc=60), _y(12, btc=-50), _y(9, btc=-30), _y(-8, btc=40)])
    assert v.startswith("fits some markets only")


def test_sat_out_years_dont_count():
    assert D.verdict([_y(5, n=2), _y(5, n=1), _y(5)]) == "too few years with trades to judge"
