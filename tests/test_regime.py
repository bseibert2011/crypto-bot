from datetime import datetime, timedelta, timezone

from bot.lab import regime, venue

T0 = datetime(2024, 1, 1, tzinfo=timezone.utc)


def _btc(path):
    return [{"t": (T0 + timedelta(days=i)).strftime("%Y-%m-%dT00:00:00Z"), "c": c} for i, c in enumerate(path)]


def test_market_states_use_only_earlier_days():
    up = [100 * 1.01 ** i for i in range(260)]
    reg = regime.daily(_btc(up))
    assert set(reg.values()) == {"bull"} and len(reg) == 60
    down = up + [up[-1] * 0.99 ** i for i in range(1, 120)]
    reg = regime.daily(_btc(down))
    assert reg[(T0 + timedelta(days=260)).strftime("%Y-%m-%d")] == "bull"        # yesterday was still a rising day
    assert reg[(T0 + timedelta(days=378)).strftime("%Y-%m-%d")] == "bear"
    assert "sideways" in reg.values()


def test_trades_are_grouped_by_the_day_they_were_opened():
    reg = {"2024-08-01": "bull", "2024-08-02": "bear"}
    t = lambda ts, h, pct: {"side": "sell", "ts": ts, "held_hours": h, "pnl_pct": pct}
    br = regime.by_regime([[t("2024-08-02T05:00:00+00:00", 10, 0.02), t("2024-08-02T12:00:00+00:00", 2, -0.01)]], reg)
    assert br["bull"] == {"n": 1, "avg": 2.0} and br["bear"] == {"n": 1, "avg": -1.0} and br["sideways"]["n"] == 0


def test_summary():
    mk = lambda b, r, s: {"bull": {"n": 20, "avg": b}, "bear": {"n": 20, "avg": r}, "sideways": {"n": 20, "avg": s}}
    assert regime.summary(mk(1, 1, 1)) == "makes money in every market state"
    assert regime.summary(mk(-1, 1, -1)) == "only makes money in bear markets"


def test_costs_doubled():
    p = {"venue": "cb_futures", "fee": 0.0, "slippage": 0.0}
    one, two = venue.params(p, "BTC/USD", 90000.0), venue.params({**p, "cost_x": 2.0}, "BTC/USD", 90000.0)
    assert abs(two["fee"] - 2 * one["fee"]) < 1e-12 and abs(two["slippage"] - 2 * one["slippage"]) < 1e-12
    assert two["funding_per_hour"] == 2 * one["funding_per_hour"]
    plain = venue.params({"fee": 0.001, "slippage": 0.0005, "cost_x": 2.0}, "BTC/USD")
    assert plain["fee"] == 0.002 and plain["slippage"] == 0.001


def test_state_on_a_day_uses_only_earlier_days():
    up = [100 * 1.01 ** i for i in range(260)]
    rows = _btc(up)
    day = rows[230]["t"][:10]
    assert regime.state_on(rows, day) == regime.daily(rows)[day] == "bull"
    assert regime.state_on(rows[:150], rows[149]["t"][:10]) is None            # under 200 days: unknown


def test_market_specialists_only_trade_in_their_markets():
    from bot.lab.backtest import run_backtest
    from tests.test_chart import _b5
    from tests.test_core import P
    bars = {"BTC/USD": _b5(12 * 24 * 14, drift=0.002)}
    v = [{"id": "Q", "name": "any market", "family": "random", "check_every": 15, "set": {"rand_pct": 0.05}},
         {"id": "QB", "name": "bull only", "family": "random", "check_every": 15, "set": {"rand_pct": 0.05, "states": ["bull"]}}]
    days = sorted({b["t"][:10] for b in bars["BTC/USD"]})
    states = {d: ("bull" if i % 2 else "bear") for i, d in enumerate(days)}
    out = run_backtest(bars, P, variants=v, warmup_days=3, states=states)
    tr = [t for t in out["trades"]["QB"] if t["side"] == "buy"]
    assert tr and all(states[t["ts"][:10]] == "bull" for t in tr)
    assert len([t for t in out["trades"]["Q"] if t["side"] == "buy"]) > len(tr)
    none = run_backtest(bars, P, variants=v, warmup_days=3, states={})
    assert not none["trades"]["QB"]                                              # unknown state: it sits out
