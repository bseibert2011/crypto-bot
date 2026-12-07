from datetime import datetime, timedelta, timezone

import pytest

from bot import coinbase
from bot.coinbase import CoinbaseData

NOW = datetime(2026, 12, 7, 20, 7, 30, tzinfo=timezone.utc)


class Resp:
    def __init__(self, code, j=None):
        self.status_code, self._j = code, j

    def json(self):
        return self._j


class FakeCoinbase:
    """Answers like api.exchange.coinbase.com: candles newest first, at most 300 per request, only minutes with trades."""
    def __init__(self, fail_first=0):
        self.headers, self.requests, self.fail = {}, [], fail_first

    def get(self, url, params=None, timeout=None):
        self.requests.append((url, dict(params or {})))
        if self.fail:
            self.fail -= 1
            return Resp(429)
        path = url.replace(coinbase.BASE, "")
        if path == "/products":
            return Resp(200, [{"id": "BTC-USD", "quote_currency": "USD", "status": "online", "trading_disabled": False},
                              {"id": "PEPE-USD", "quote_currency": "USD", "status": "online", "trading_disabled": False},
                              {"id": "OLD-USD", "quote_currency": "USD", "status": "delisted", "trading_disabled": True},
                              {"id": "BTC-EUR", "quote_currency": "EUR", "status": "online", "trading_disabled": False}])
        if path.endswith("/ticker"):
            if "NOPE" in path:
                return Resp(404, {"message": "NotFound"})
            return Resp(200, {"ask": "101.5", "bid": "101.0", "price": "101.2", "time": "2026-12-07T20:07:29Z"})
        if path.endswith("/candles"):
            g = params["granularity"]
            s = int(datetime.fromisoformat(params["start"].replace("Z", "+00:00")).timestamp())
            e = int(datetime.fromisoformat(params["end"].replace("Z", "+00:00")).timestamp())
            ts = [t for t in range(s, e + 1, g) if (t // g) % 7 != 3]      # some minutes had no trades
            if len(ts) > 300:
                return Resp(400, {"message": "too many candles"})
            ts.append(int(NOW.timestamp()) // g * g)                       # the still-forming candle
            return Resp(200, [[t, 9.0, 11.0, 10.0, 10.5, 2.0] for t in sorted(set(ts), reverse=True)])
        return Resp(404)


def cb(**kw):
    return CoinbaseData(session=FakeCoinbase(**kw), pace=0)


def test_candles_are_finished_only_oldest_first_and_paged_under_300():
    d = cb()
    out = d.bars(["BTC/USD"], "5Min", NOW - timedelta(days=3), NOW)["BTC/USD"]
    ts = [b["t"] for b in out]
    assert ts == sorted(ts) and len(ts) == len(set(ts))
    last = datetime.fromisoformat(ts[-1].replace("Z", "+00:00"))
    assert last + timedelta(minutes=5) <= NOW                        # forming candle left out
    assert out[0] == {"t": out[0]["t"], "o": 10.0, "h": 11.0, "l": 9.0, "c": 10.5, "v": 2.0}
    assert len(out) > 600 and len(d.s.requests) >= 3                  # 864 five-minute slots, needed 3+ pages
    assert all(r[0].endswith("/products/BTC-USD/candles") for r in d.s.requests)


@pytest.mark.parametrize("tf", ["1Min", "5Min", "15Min", "1Hour"])
def test_every_candle_size(tf):
    out = cb().bars(["BTC/USD", "PEPE/USD"], tf, NOW - timedelta(hours=12), NOW)
    assert set(out) == {"BTC/USD", "PEPE/USD"} and out["PEPE/USD"]


def test_quotes_skip_unknown_coins_and_retry_when_told_to_slow_down(monkeypatch):
    monkeypatch.setattr(coinbase.time, "sleep", lambda s: None)
    d = cb(fail_first=2)
    q = d.latest_quotes(["BTC/USD", "NOPE/USD"])
    assert q == {"BTC/USD": {"ap": 101.5, "bp": 101.0, "t": "2026-12-07T20:07:29Z"}}


def test_listed_coins_and_universe_is_alpaca_and_coinbase(monkeypatch):
    d = cb()
    assert d.products() == {"BTC/USD", "PEPE/USD"}
    from bot import data as alp
    monkeypatch.setattr(alp.AlpacaData, "discover_universe", lambda self: ["BTC/USD", "PEPE/USD", "SKY/USD"])
    assert d.discover_universe() == ["BTC/USD", "PEPE/USD"]


def test_dashboard_timeframes_all_supported():
    from bot.data import TF_MINUTES
    assert set(TF_MINUTES) <= set(coinbase.GRANULARITY)
