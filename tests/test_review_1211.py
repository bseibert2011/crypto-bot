"""Claude review 2026-12-11: two new entry families, capitulation (selling climax) and btc_lead (Bitcoin leads, the
laggard follows), 24-hour holds for some flush-bounce ideas, and the hand-made strategies CP1, CP2 and G7."""
import json
from datetime import timedelta
from pathlib import Path

import pytest

from bot.lab import engine, manage, signals
from bot.lab.variants import EXTRA_SETTINGS, params_for
from tests.test_core import P, T0
from tests.test_shorts import SP

ROOT = Path(__file__).resolve().parent.parent


def bars(closes, vols=None, step=15):
    vols = vols or [100.0] * len(closes)
    out = []
    for i, x in enumerate(closes):
        o = closes[i - 1] if i else x
        out.append({"t": engine.iso(T0 + timedelta(minutes=step * i)), "o": o, "h": max(o, x) * 1.002,
                    "l": min(o, x) * 0.998, "c": x, "v": vols[i]})
    return out


# ---------- capitulation (selling climax)
FLAT = [100.0] * 30
FALL = [98.0, 96.0, 94.0, 92.0, 90.0, 88.0]                      # -12% in 1.5 hours
CLIMAX_VOLS = [100.0] * 30 + [150, 150, 200, 200, 300, 600]       # the last falling candle: 6x the usual volume
TURN = 89.0                                                        # first up candle, 1.1% off the low


def cap_snap(closes, vols=None, frac=1.0):
    return {"b15": bars(closes, vols), "frac": frac}


CAP = {"cap_look": 48, "cap_drop": 0.10, "cap_recent": 4, "cap_vol": 3.0, "max_rebound": 0.05,
       "stop_move_x": 1.0, "stop_min": 0.015, "stop_max": 0.12}


def test_capitulation_fires_on_a_turn_after_a_climax_flush():
    m = cap_snap(FLAT + FALL + [TURN], CLIMAX_VOLS + [400])
    s = signals.capitulation(m, CAP)
    assert s is not None and s > 10                               # ~12% fall plus the climax bonus


def test_capitulation_stays_quiet_otherwise():
    up = FLAT + FALL + [TURN]
    v = CLIMAX_VOLS + [400]
    assert signals.capitulation(cap_snap(up, [100.0] * len(up)), CAP) is None              # no volume climax
    assert signals.capitulation(cap_snap(up, v), {**CAP, "cap_drop": 0.15}) is None         # fall too small
    assert signals.capitulation(cap_snap(FLAT + FALL + [87.0], v), CAP) is None             # still falling
    assert signals.capitulation(cap_snap(FLAT + FALL + [93.0], v), CAP) is None             # already 5.7% off the low
    late = FLAT + FALL + [88.5, 88.6, 88.7, 88.6, 88.5, 88.4, 89.0]                  # the low was 5+ candles ago
    assert signals.capitulation(cap_snap(late, v + [100] * 7), CAP) is None
    assert signals.capitulation(cap_snap(up[-10:], v[-10:]), CAP) is None                 # too little history
    calm = [100.0] * 36 + [100.5]
    assert signals.capitulation(cap_snap(calm), CAP) is None


def test_capitulation_needs_the_low_to_hold():
    """A candle that dips under the climax low is a new leg down, not a bounce, even if it closes up."""
    b = bars(FLAT + FALL + [TURN], CLIMAX_VOLS + [400])
    b[-1]["l"] = 86.0
    assert signals.capitulation({"b15": b, "frac": 1.0}, CAP) is None


def test_capitulation_stop_sits_just_under_the_climax_low():
    m = cap_snap(FLAT + FALL + [TURN], CLIMAX_VOLS + [400])
    low = 88.0 * 0.998
    assert signals.capitulation_stop(m, CAP) == pytest.approx(TURN / low - 1 + 0.003)
    assert signals.capitulation_stop(m, {**CAP, "stop_move_x": 10}) == CAP["stop_max"]     # clamped
    assert signals.capitulation_stop(cap_snap([100.0] * 40), CAP) is None


def test_capitulation_never_uses_candles_after_the_current_one():
    closes = FLAT + FALL + [TURN, 90.0, 89.5, 90.5, 91.0]
    vols = CLIMAX_VOLS + [400, 300, 200, 250, 200]
    for k in range(22, len(closes)):
        wild = closes[:k] + [x * 3 for x in closes[k:]]
        wv = vols[:k] + [x * 50 for x in vols[k:]]
        for i in range(21, k):
            assert (signals.capitulation(cap_snap(closes[:i + 1], vols[:i + 1]), CAP)
                    == signals.capitulation(cap_snap(wild[:i + 1], wv[:i + 1]), CAP))
    hits = [i for i in range(21, len(closes))
            if signals.capitulation(cap_snap(closes[:i + 1], vols[:i + 1]), CAP) is not None]
    assert hits == [36, 37, 39, 40]                               # the up candles while the low holds


def test_capitulation_trades_through_the_engine_with_its_own_stop_and_as_a_short():
    s = {"id": "CP", "family": "capitulation", "check_every": 15, "set": {}}
    p = {**P, **CAP, "max_positions": 1, "position_pct": 0.5}
    b = bars(FLAT + FALL + [TURN], CLIMAX_VOLS + [400])
    m = {"DOGE/USD": {"bid": TURN, "ask": TURN * 1.001, "atr": 1.0, "trend": False, "frac": 1.0, "b15": b,
                      "base": b[-1:]}}
    t = engine.step(engine.fresh_book(p), s, p, T0 + timedelta(hours=10), m, 0.0, True)
    assert t and t[0]["side"] == "buy"
    assert t[0]["stop"] == pytest.approx(t[0]["price"] * (1 - signals.capitulation_stop(
        {"b15": b, "frac": 1.0}, p)), rel=1e-6)
    # the short mirror: a blow-off top on climax volume that turns down
    top = [100.0] * 30 + [102.0, 104.0, 106.5, 109.0, 111.5, 114.0, 113.0]
    bt = bars(top, CLIMAX_VOLS + [400])
    ms = {"DOGE/USD": {"bid": 113.0, "ask": 113.1, "atr": 1.0, "trend": False, "frac": 1.0, "b15": bt, "base": bt[-1:]}}
    ps = {**SP, **CAP, "max_positions": 1, "position_pct": 0.5}
    t = engine.step(engine.fresh_book(ps), s, ps, T0 + timedelta(hours=10), ms, 0.0, True)
    assert t and t[0]["side"] == "short"


# ---------- btc_lead (Bitcoin leads, the laggard follows)
def lead_snap(btc_closes, coin_closes, sym="SOL/USD", frac=1.0):
    return {"b15": bars(coin_closes), "btc_b15": bars(btc_closes), "frac": frac, "symbol": sym}


BL = {"lead_bars": 2, "lead_btc": 0.008, "lag_frac": 0.3}
BTC_UP = [50000.0] * 20 + [50300.0, 50600.0]                       # +1.2% over the last 2 candles
COIN_FLAT = [10.0] * 20 + [10.01, 10.02]                           # +0.2%: lagging


def test_btc_lead_fires_when_bitcoin_ran_and_the_coin_lagged():
    assert signals.btc_lead(lead_snap(BTC_UP, COIN_FLAT), BL) == pytest.approx(1.0, abs=0.01)


def test_btc_lead_stays_quiet_otherwise():
    assert signals.btc_lead(lead_snap(BTC_UP, [10.0] * 20 + [10.05, 10.10]), BL) is None   # coin already followed
    assert signals.btc_lead(lead_snap([50000.0] * 22, COIN_FLAT), BL) is None              # Bitcoin didn't move
    assert signals.btc_lead(lead_snap(BTC_UP, COIN_FLAT, sym="BTC/USD"), BL) is None      # never Bitcoin itself
    assert signals.btc_lead({"b15": bars(COIN_FLAT), "frac": 1.0, "symbol": "SOL/USD"}, BL) is None   # no BTC data
    m = lead_snap(BTC_UP, COIN_FLAT)
    m["btc_b15"] = m["btc_b15"][:-1]                                                       # BTC a candle behind
    assert signals.btc_lead(m, BL) is None
    down = lead_snap(BTC_UP, [10.0] * 20 + [10.01, 9.99])
    assert signals.btc_lead(down, {**BL, "lead_turn": True}) is None                       # coin's candle is down
    assert signals.btc_lead(down, BL) is not None
    assert signals.btc_lead(lead_snap(BTC_UP, COIN_FLAT), {**BL, "coins": ["ETH/USD"]}) is None


def test_btc_lead_never_uses_candles_after_the_current_one():
    btc = BTC_UP + [50900.0, 51000.0, 50000.0]
    coin = COIN_FLAT + [10.03, 10.2, 9.0]
    for k in range(21, len(btc)):
        wb, wc = btc[:k] + [x * 2 for x in btc[k:]], coin[:k] + [x / 2 for x in coin[k:]]
        for i in range(18, k):
            assert (signals.btc_lead(lead_snap(btc[:i + 1], coin[:i + 1]), BL)
                    == signals.btc_lead(lead_snap(wb[:i + 1], wc[:i + 1]), BL))


def test_btc_lead_trades_through_the_engine_and_as_a_short():
    s = {"id": "BL", "family": "btc_lead", "check_every": 5, "set": {}}
    p = {**P, **BL, "stop_min": 0.01, "stop_max": 0.06, "max_positions": 1, "position_pct": 0.5}

    def market(btc, coin):
        b, c = bars(btc), bars(coin)
        return {"BTC/USD": {"bid": btc[-1], "ask": btc[-1] + 1, "atr": 100.0, "trend": True, "frac": 1.0, "b15": b,
                            "base": b[-1:]},
                "SOL/USD": {"bid": coin[-1], "ask": coin[-1] * 1.001, "atr": 0.05, "trend": True, "frac": 1.0, "b15": c,
                            "base": c[-1:]}}
    t = engine.step(engine.fresh_book(p), s, p, T0 + timedelta(hours=6), market(BTC_UP, COIN_FLAT), 0.0, True)
    assert [x["symbol"] for x in t] == ["SOL/USD"] and t[0]["side"] == "buy"
    btc_down = [50000.0] * 20 + [49700.0, 49400.0]
    coin_still = [10.0] * 20 + [9.99, 9.98]
    ps = {**SP, **BL, "stop_min": 0.01, "stop_max": 0.06, "max_positions": 1, "position_pct": 0.5}
    t = engine.step(engine.fresh_book(ps), s, ps, T0 + timedelta(hours=6), market(btc_down, coin_still), 0.0, True)
    assert [x["symbol"] for x in t] == ["SOL/USD"] and t[0]["side"] == "short"


# ---------- the daily job explores them
def _ideas(fam, days=40):
    out = []
    for d in range(days):
        day = f"2026-{11 + d // 28:02d}-{d % 28 + 1:02d}"
        out += [x for x in manage.make_candidates(day, set()) if x["family"] == fam]
    return out


def test_random_capitulation_ideas_are_valid_with_short_fixed_target_holds():
    found = _ideas("capitulation")
    assert len(found) >= 8
    for x in found:
        st = x["set"]
        assert set(st) <= set(P) | EXTRA_SETTINGS and x["about"] and x["check_every"] == 15
        assert st["trail_start_r"] == 99 and st["time_stop_hours"] <= 24 and 0.06 <= st["cap_drop"] <= 0.18
    assert any(x["set"].get("chart") == 60 for x in found) and any("chart" not in x["set"] for x in found)


def test_random_btc_lead_ideas_are_valid_and_keep_15_minute_candles():
    found = _ideas("btc_lead")
    assert len(found) >= 8
    for x in found:
        st = x["set"]
        assert set(st) <= set(P) | EXTRA_SETTINGS and x["about"] and "chart" not in st
        assert 0.004 <= st["lead_btc"] <= 0.015 and st["time_stop_hours"] <= 12


def test_some_flush_bounce_ideas_sell_within_24_hours():
    found = _ideas("flush_bounce")
    short = [x for x in found if x["set"]["time_stop_hours"] == 24]
    assert short and len(short) < len(found)
    assert all("or after 24h" in x["about"] for x in short)


# ---------- the hand-made strategies
def test_cp1_cp2_g7_are_active_valid_and_in_the_2_year_check():
    doc = json.loads((ROOT / "lab" / "strategies.json").read_text())
    act = {s["id"]: s for s in doc["strategies"] if s.get("status") == "active"}
    for i, fam in (("CP1", "capitulation"), ("CP2", "capitulation"), ("G7", "btc_lead")):
        s = act[i]
        assert s["family"] == fam and s.get("long_check") and set(s["set"]) <= set(P) | EXTRA_SETTINGS
        params_for(s, P)
    assert act["G7"]["origin"] == "grok" and act["CP1"]["origin"] == act["CP2"]["origin"] == "claude"
    assert len(act) <= manage.MAX_ACTIVE
    assert sum(1 for s in act.values() if s.get("origin") == "grok") * 4 <= len(act)
    for i in ("LV2", "LV6", "LV7", "LV8", "LV10"):
        assert i not in act
