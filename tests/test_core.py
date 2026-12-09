import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from bot.indicators import ema, atr
from bot.strategy import entry_signal, initial_stop, trail_multiple
from bot.ledger import Ledger, manage_position

P = json.loads((Path(__file__).parent.parent / "config" / "params.json").read_text())
T0 = datetime(2026, 12, 7, 0, 0, tzinfo=timezone.utc)


def bar(i, o, h, l, c, v=100.0):
    return {"t": (T0 + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": h, "l": l, "c": c, "v": v}


def flat(n, price=1.0, v=100.0, start=0):
    return [bar(start + i, price, price * 1.01, price * 0.99, price, v) for i in range(n)]


def hourly_up(n=60):
    return [bar(i * 4, 1 + i * 0.001, 1 + i * 0.001, 1 + i * 0.001, 1 + i * 0.001) for i in range(n)]


# ---------- indicators
def test_ema_constant_series():
    assert ema([2.0] * 30, 10) == pytest.approx(2.0)


def test_atr_simple():
    bars = [bar(i, 10, 11, 9, 10) for i in range(20)]
    assert atr(bars, 14) == pytest.approx(2.0)


# ---------- entry
def test_breakout_with_volume_and_trend_signals():
    b15 = flat(30) + [bar(30, 1.0, 1.06, 1.0, 1.05, v=300)]
    sig = entry_signal(b15, hourly_up(), btc_change_4h=0.0, p=P)
    assert sig is not None and sig["vol_ratio"] == pytest.approx(3.0)


def test_no_signal_without_volume():
    b15 = flat(30) + [bar(30, 1.0, 1.06, 1.0, 1.05, v=150)]
    assert entry_signal(b15, hourly_up(), 0.0, P) is None


def test_no_signal_when_btc_dumping():
    b15 = flat(30) + [bar(30, 1.0, 1.06, 1.0, 1.05, v=300)]
    assert entry_signal(b15, hourly_up(), -0.05, P) is None


def test_no_signal_in_downtrend():
    down = [bar(i * 4, 2 - i * 0.01, 2 - i * 0.01, 2 - i * 0.01, 2 - i * 0.01) for i in range(60)]
    b15 = flat(30) + [bar(30, 1.0, 1.06, 1.0, 1.05, v=300)]
    assert entry_signal(b15, down, 0.0, P) is None


def test_initial_stop_clamped():
    assert initial_stop(100.0, atr_value=0.5, p=P) == pytest.approx(96.0)    # 1% -> min 4%
    assert initial_stop(100.0, atr_value=10.0, p=P) == pytest.approx(88.0)   # 20% -> max 12%
    assert initial_stop(100.0, atr_value=3.0, p=P) == pytest.approx(94.0)    # 2x ATR = 6%


def test_trail_multiple_loosens_with_gain():
    assert trail_multiple(0.05, P) == 3.0
    assert trail_multiple(0.12, P) == 4.0
    assert trail_multiple(0.40, P) == 5.0


# ---------- ledger
def new_ledger():
    return Ledger.fresh(P)


def test_buy_charges_fee_and_slippage():
    L = new_ledger()
    t = L.buy("DOGE/USD", ask=1.0, dollars=200.0, stop=0.9, when=T0, p=P)
    assert L.cash == pytest.approx(300.0)
    pos = L.positions["DOGE/USD"]
    assert pos["entry"] == pytest.approx(1.001)
    assert pos["qty"] == pytest.approx(200 * (1 - 0.0025) / 1.001)
    assert t["side"] == "buy"


def test_winning_sell_puts_half_profit_in_vault():
    L = new_ledger()
    L.buy("DOGE/USD", ask=1.0, dollars=200.0, stop=0.9, when=T0, p=P)
    qty = L.positions["DOGE/USD"]["qty"]
    t = L.sell("DOGE/USD", price=2.0, reason="trail", when=T0 + timedelta(hours=3), p=P)
    proceeds = qty * 2.0 * (1 - 0.001) * (1 - 0.0025)
    profit = proceeds - 200.0
    assert t["pnl"] == pytest.approx(profit)
    assert L.vault == pytest.approx(profit / 2)
    assert L.cash == pytest.approx(300.0 + proceeds - profit / 2)
    assert "DOGE/USD" not in L.positions


def test_losing_sell_vault_untouched():
    L = new_ledger()
    L.buy("DOGE/USD", ask=1.0, dollars=200.0, stop=0.9, when=T0, p=P)
    L.sell("DOGE/USD", price=0.9, reason="stop", when=T0, p=P)
    assert L.vault == 0.0
    assert L.cash < 500.0


def test_tradable_excludes_vault_and_floor_blocks_entries():
    L = new_ledger()
    L.vault = 100.0
    L.cash = 340.0
    assert L.tradable({}) == pytest.approx(340.0)
    L.cash = 150.0                               # total 250: at the floor
    assert not L.can_open({}, now=T0 + timedelta(days=1), p=P)


def test_floor_counts_the_vault_so_banked_profit_cannot_stop_a_bot_that_is_ahead():
    L = new_ledger()
    L.vault = 200.0                              # banked from earlier wins
    L.cash = 250.0                               # trading money at the old floor, but total $450
    assert L.can_open({}, now=T0, p=P)
    L.cash = 40.0                                # total $240: below the floor
    assert not L.can_open({}, now=T0 + timedelta(days=1), p=P)
    L.cash = 120.0                               # recovered above it: trades again (no latch)
    assert L.can_open({}, now=T0 + timedelta(days=2), p=P)


def test_daily_halt_blocks_after_10pct_drop():
    L = new_ledger()
    assert L.can_open({}, now=T0, p=P)          # sets day start = 500
    L.cash = 449.0
    assert not L.can_open({}, now=T0 + timedelta(hours=1), p=P)
    assert L.can_open({}, now=T0 + timedelta(days=1), p=P)   # new day resets


# ---------- exits
def open_pos(L, entry_ask=1.0, stop=0.95):
    L.buy("X/USD", ask=entry_ask, dollars=200.0, stop=stop, when=T0, p=P)
    return L.positions["X/USD"]


def test_stop_hit_fills_at_stop_or_gap_open():
    L = new_ledger()
    open_pos(L, stop=0.95)
    bars = [bar(1, 0.99, 1.0, 0.94, 0.95)]
    ex = manage_position(L.positions["X/USD"], bars, atr_value=0.02, now=T0 + timedelta(minutes=30), p=P)
    assert ex == {"price": 0.95, "reason": "stop"}
    bars = [bar(2, 0.90, 0.92, 0.88, 0.9)]   # gapped below stop (next, unseen bar)
    ex = manage_position(L.positions["X/USD"], bars, atr_value=0.02, now=T0 + timedelta(minutes=30), p=P)
    assert ex == {"price": 0.90, "reason": "stop"}


def test_trailing_stop_ratchets_up_and_never_down():
    L = new_ledger()
    pos = open_pos(L, stop=0.95)              # risk ~5%, trail starts at +7.5%
    manage_position(pos, [bar(1, 1.0, 1.10, 1.0, 1.09)], atr_value=0.01, now=T0 + timedelta(minutes=30), p=P)
    assert pos["trailing"] is True
    assert pos["stop"] == pytest.approx(1.10 - 3 * 0.01)
    manage_position(pos, [bar(2, 1.09, 1.09, 1.08, 1.085)], atr_value=0.05, now=T0 + timedelta(minutes=45), p=P)
    assert pos["stop"] == pytest.approx(1.07)   # wider ATR would lower it; it must not drop
    assert pos["mfe"] == pytest.approx(1.10 / pos["entry"] - 1)


def test_time_stop_after_24h_without_gain():
    L = new_ledger()
    pos = open_pos(L, stop=0.9)
    ex = manage_position(pos, [bar(97, 1.0, 1.01, 0.99, 1.005)], atr_value=0.01,
                         now=T0 + timedelta(hours=24, minutes=15), p=P)
    assert ex["reason"] == "time" and ex["price"] == 1.005


def test_already_seen_bars_ignored():
    L = new_ledger()
    pos = open_pos(L, stop=0.95)
    pos["last_bar"] = bar(5, 1, 1, 1, 1)["t"]
    ex = manage_position(pos, [bar(3, 1.0, 1.0, 0.5, 0.6)], atr_value=0.01, now=T0 + timedelta(hours=2), p=P)
    assert ex is None
