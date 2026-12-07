import json
import threading
import urllib.request
from datetime import timedelta
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError

import pytest

from bot import dashboard, run
from tests.test_core import P, T0, bar, flat
from tests.test_cycle import FakeData, setup


@pytest.fixture
def books(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    dashboard._cache.clear()
    doge = flat(39) + [bar(39, 1.0, 1.06, 1.0, 1.05, v=400)]
    now = T0 + timedelta(minutes=15 * 40)
    run.cycle(now, FakeData({"DOGE/USD": doge}), P)
    return now


def test_state_shows_open_trade_with_live_price(books):
    s = dashboard.build_state(FakeData({}), books + timedelta(minutes=5))
    assert s["start_cash"] == 500 and len(s["positions"]) == 1
    p = s["positions"][0]
    assert p["symbol"] == "DOGE/USD" and p["price"] == pytest.approx(1.045)
    assert p["pnl"] == pytest.approx(p["value"] - 200)
    assert s["trades"][0]["side"] == "buy" and isinstance(s["trades"][0]["price"], float)
    assert s["equity_series"][-1]["live"] and s["equity"] == pytest.approx(s["cash"] + p["value"])
    json.dumps(s, allow_nan=False, default=str)


def test_state_survives_half_written_ledger(books):
    dashboard.build_state(FakeData({}), books)
    (run.ROOT / "state" / "ledger.json").write_text('{"cash": 3')
    assert len(dashboard.build_state(FakeData({}), books)["positions"]) == 1


def test_bad_symbols_are_refused(books):
    for bad in ["../etc", "DOGE", "doge/usd", "A" * 20 + "/USD"]:
        with pytest.raises(dashboard.BadRequest):
            dashboard.build_bars(FakeData({}), books, bad, "15Min")
    with pytest.raises(dashboard.BadRequest):
        dashboard.build_bars(FakeData({}), books, "DOGE/USD", "1Day")


def test_server_serves_page_and_api(books):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), dashboard.make_handler(FakeData({})))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    try:
        assert b"Claude's crypto bot" in urllib.request.urlopen(base + "/").read()
        s = json.loads(urllib.request.urlopen(base + "/api/state?watch=BTC/USD").read())
        assert "BTC/USD" in s["prices"]
        b = json.loads(urllib.request.urlopen(base + "/api/bars?symbol=DOGE/USD&tf=15Min").read())
        assert b["bars"]
        with pytest.raises(HTTPError) as e:
            urllib.request.urlopen(base + "/api/bars?symbol=..%2Fx&tf=15Min")
        assert e.value.code == 400
        with pytest.raises(HTTPError) as e:
            urllib.request.urlopen(base + "/config/params.json")
        assert e.value.code == 404
    finally:
        srv.shutdown()


class _Resp:
    status_code = 200

    def __init__(self, j):
        self._j = j

    def json(self):
        return self._j


class _Session:
    """Stands in for Alpaca: one finished bar and one still forming."""
    def __init__(self, now, minutes):
        done = (now - timedelta(minutes=2 * minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")
        live = (now - timedelta(minutes=minutes // 2 or 0, seconds=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.bars = [{"t": done, "o": 1, "h": 1, "l": 1, "c": 1, "v": 1},
                     {"t": live, "o": 1, "h": 1, "l": 1, "c": 1, "v": 1}]

    def get(self, url, params, timeout):
        return _Resp({"bars": {"DOGE/USD": self.bars}})


@pytest.mark.parametrize("tf,minutes", [("1Min", 1), ("5Min", 5), ("15Min", 15), ("1Hour", 60)])
def test_every_chart_timeframe_loads_with_forming_candle(tf, minutes):
    from datetime import datetime, timezone
    from bot.data import AlpacaData
    dashboard._cache.clear()
    now = datetime(2026, 12, 7, 19, 7, 40, tzinfo=timezone.utc)
    r = dashboard.build_bars(AlpacaData(_Session(now, minutes)), now, "DOGE/USD", tf)
    assert len(r["bars"]) == 2      # the candle still forming is included so the chart can move with it


def test_price_endpoint(books):
    assert dashboard.build_price(FakeData({}), "DOGE/USD")["price"] == pytest.approx(1.045)
    with pytest.raises(dashboard.BadRequest):
        dashboard.build_price(FakeData({}), "../x")
