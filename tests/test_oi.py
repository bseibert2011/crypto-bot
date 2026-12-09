from datetime import datetime, timedelta, timezone

from bot.lab import context, oi

T0 = datetime(2026, 12, 1, tzinfo=timezone.utc)


class R:
    def __init__(self, j, code=200):
        self.j, self.status_code, self.headers = j, code, {}

    def json(self):
        return self.j


class S:
    def get(self, url, params=None, headers=None, timeout=None):
        assert headers["api_key"] == "k"
        if url.endswith("/exchanges"):
            return R([{"name": "Binance", "code": "A"}, {"name": "Bybit", "code": "6"}])
        if url.endswith("/future-markets"):
            return R([{"symbol": "BTCUSDT_PERP.A", "exchange": "A", "base_asset": "BTC", "quote_asset": "USDT", "is_perpetual": True, "margined": "STABLE"},
                      {"symbol": "1000PEPEUSDT_PERP.A", "exchange": "A", "base_asset": "1000PEPE", "quote_asset": "USDT", "is_perpetual": True, "margined": "STABLE"},
                      {"symbol": "BTCUSDT_PERP.6", "exchange": "6", "base_asset": "BTC", "quote_asset": "USDT", "is_perpetual": True, "margined": "STABLE"}])
        t = int(T0.timestamp())
        return R([{"symbol": params["symbols"], "history": [{"t": t, "o": 1, "h": 1, "l": 1, "c": 100.0},
                                                             {"t": t + 7200, "o": 1, "h": 1, "l": 1, "c": 110.0}]}])


def test_coinalyze_symbols_and_history(tmp_path, monkeypatch):
    from bot.lab import cache
    monkeypatch.setattr(cache, "DIR", tmp_path)
    cz = oi.Coinalyze(key="k", session=S(), pace=0)
    assert cz.symbols(["BTC/USD", "PEPE/USD", "XYZ/USD"]) == {"BTC/USD": "BTCUSDT_PERP.A", "PEPE/USD": "1000PEPEUSDT_PERP.A"}
    got = oi.fetch(["BTC/USD"], T0 - timedelta(days=1), T0 + timedelta(days=1), client=cz, log=lambda m: None)
    assert got["BTC/USD"] == [(T0 + timedelta(hours=2), 100.0), (T0 + timedelta(hours=4), 110.0)]   # known when the step ends


def test_without_a_key_the_lab_runs_without_it():
    assert oi.fetch(["BTC/USD"], T0, T0, client=oi.Coinalyze(key=""), log=lambda m: None) == {}


def test_open_interest_changes_in_context():
    hist = [(T0 + timedelta(hours=2 * i), 100.0 + i) for i in range(20)]
    tl = context.Timeline(oih={"BTC/USD": hist})
    c = tl.ctx("BTC/USD", T0 + timedelta(hours=38, minutes=5))
    assert abs(c["oi_2h"] - (119 / 118 - 1)) < 1e-9 and abs(c["oi_24h"] - (119 / 107 - 1)) < 1e-9
    live = context.Timeline(oi={"BTC/USD": [(T0 + timedelta(minutes=5 * i), 100.0 + i) for i in range(300)]})
    assert live.ctx("BTC/USD", T0 + timedelta(minutes=5 * 299))["oi_24h"] is not None
