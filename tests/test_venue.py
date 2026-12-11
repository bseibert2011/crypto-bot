from datetime import timedelta

import pytest

from bot.lab import engine, venue
from bot.lab.variants import load, params_for
from tests.test_core import P
from tests.test_shorts import SP, T0, c, mk


@pytest.fixture(autouse=True)
def fake_list(tmp_path, monkeypatch):
    f = tmp_path / "cb.json"
    f.write_text('{"contracts": {"BTC": {"contract_size": 0.01, "price": 90000}, "DOGE": {"contract_size": 5000, "price": 0.2}}}')
    monkeypatch.setattr(venue, "PATH", f)
    venue._cache["data"] = None
    yield
    venue._cache["data"] = None


def test_costs_per_coin():
    btc, doge = venue.cost("BTC/USD"), venue.cost("DOGE/USD")
    assert btc["fee"] == pytest.approx(0.0005 + 0.15 / 900) and btc["slippage"] == venue.SLIP_MAJOR
    assert doge["fee"] == pytest.approx(0.0005 + 0.15 / 1000) and doge["slippage"] == venue.SLIP_OTHER
    assert venue.listed("BTC/USD") and not venue.listed("PEPE/USD")
    assert "DOGE/USD" in venue.lab_symbols(["PEPE/USD"])


def test_lab_strategies_use_coinbase_futures_but_the_contest_rules_do_not():
    doc = load()
    a = next(s for s in doc["strategies"] if s["id"] == "A")
    other = next(s for s in doc["strategies"] if s["id"] != "A")
    assert params_for(a, P).get("venue") is None and params_for(other, P)["venue"] == "cb_futures"


def test_unlisted_coins_are_not_traded_and_listed_ones_pay_futures_costs(monkeypatch):
    monkeypatch.setattr(venue, "whole_contracts", lambda p, s, px, d: d)      # made-up prices: ignore contract sizes
    s = {"id": "S", "family": "random", "check_every": 5, "set": {}}
    p = {**P, "rand_pct": 1.0, "venue": "cb_futures", "max_positions": 3}
    led = engine.fresh_book(p)
    market = {**mk([c(0, 100, 100.2, 99.8, 100)]), "PEPE/USD": mk([c(0, 1, 1, 1, 1)], 1.0)["DOGE/USD"]}
    t = engine.step(led, s, p, T0, market, 0.0, True)
    assert [x["symbol"] for x in t] == ["DOGE/USD"]
    assert led.positions["DOGE/USD"]["entry"] == pytest.approx(100.1 * (1 + venue.SLIP_OTHER))


def test_longs_pay_funding_for_the_hours_held():
    pos = {"opened": T0.isoformat(), "side": None}
    q = venue.params({**P, "venue": "cb_futures"}, "BTC/USD", None, pos, T0 + timedelta(hours=10))
    assert q["fee"] == pytest.approx(venue.cost("BTC/USD")["fee"] + 10 * venue.FUNDING_PER_HOUR)
    assert venue.params(P, "BTC/USD") is P                                 # contest settings untouched


def test_fetch_parses_coinbase_products():
    class R:
        status_code = 200
        def json(self):
            return {"products": [{"product_id": "BIP-20DEC30-CDE", "price": "90000", "display_name": "BTC PERP",
                                  "future_product_details": {"contract_root_unit": "BTC", "contract_size": "0.01",
                                                             "contract_expiry_type": "PERPETUAL"}},
                                 {"product_id": "BIT-26DEC26-CDE", "price": "90000", "display_name": "BTC 26 DEC 26",
                                  "future_product_details": {"contract_root_unit": "BTC", "contract_size": "0.01",
                                                             "contract_expiry_type": "EXPIRING"}},
                                 {"product_id": "SOL-PERP-INTX", "price": "150", "display_name": "SOL PERP",
                                  "future_product_details": {"contract_root_unit": "SOL", "contract_size": "1",
                                                             "contract_expiry_type": "PERPETUAL"}}]}
    class S:
        def get(self, *a, **k):
            return R()
    got = venue.fetch(S())
    assert list(got) == ["BTC"] and got["BTC"]["product_id"] == "BIP-20DEC30-CDE"      # no international (INTX) perps


def test_lab_watches_only_the_busiest_extra_coins(monkeypatch):
    monkeypatch.setattr(venue, "MAX_EXTRA", 1)
    venue._cache["data"] = {"BTC": {"volume_usd": 9e9}, "DOGE": {"volume_usd": 5e6}, "SUI": {"volume_usd": 8e7}}
    assert venue.lab_symbols(["BTC/USD", "PEPE/USD"]) == ["BTC/USD", "PEPE/USD", "SUI/USD"]


def test_lab_trades_whole_contracts():
    p = {**P, "venue": "cb_futures"}
    assert venue.whole_contracts(p, "BTC/USD", 90000, 3000) == 2700          # 3 contracts of 0.01 BTC
    assert venue.whole_contracts(p, "BTC/USD", 90000, 800) == 0               # less than one contract
    assert venue.whole_contracts(P, "BTC/USD", 90000, 800) == 800             # contest rules: unchanged
    assert venue.whole_contracts(p, "PEPE/USD", 1.0, 123) == 123              # size unknown: unchanged


def test_lab_accounts_start_with_ten_thousand():
    doc = load()
    other = next(s for s in doc["strategies"] if s["id"] != "A")
    assert params_for(other, P)["start_cash"] == 10000 and params_for(other, P)["floor"] == 2000


def test_returns_are_measured_against_each_strategys_own_account():
    from datetime import timedelta as td
    from bot.lab.backtest import run_backtest
    bars = {"BTC/USD": [{"t": (T0 + td(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": 100, "h": 100.1, "l": 99.9,
                         "c": 100.0, "v": 1.0} for i in range(288 * 11)]}
    v = [{"id": "Q", "name": "q", "family": "random", "check_every": 15, "set": {"rand_pct": 0.0}},
         {"id": "A", "name": "a", "family": "breakout", "check_every": 15, "set": {}}]
    out = run_backtest(bars, P, variants=v)
    r = {x["id"]: x for x in out["results"]}
    assert r["Q"]["value"] == 10000 and r["Q"]["return_pct"] == 0 and r["A"]["value"] == 500


def test_stock_index_contracts_dont_take_coin_slots(monkeypatch):
    from bot.lab import venue
    fake = {f"C{i}": {"volume_usd": 100 - i} for i in range(20)}
    fake.update({"CDEUS5": {"volume_usd": 1e9}, "CDETEK": {"volume_usd": 1e9}})
    monkeypatch.setattr(venue, "contracts", lambda path=None: fake)
    got = venue.lab_symbols(["BTC/USD"])
    assert not any(s.startswith("CDE") for s in got) and len(got) == 1 + venue.MAX_EXTRA
