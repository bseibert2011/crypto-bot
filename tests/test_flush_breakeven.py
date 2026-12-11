"""Claude review 2026-12-09: the flush-bounce family (3-day fall, then the first up candle), the 3-day change in
market context, the breakeven-stop setting, and 2-year rescues making room in a full lab."""
from datetime import timedelta

import pytest

from bot.lab import context, engine, manage, signals
from bot.lab.shorts import flip_ctx
from bot.lab.variants import EXTRA_SETTINGS
from bot.ledger import manage_position
from tests.test_context import D0, days
from tests.test_core import P, T0, bar
from tests.test_grok_ideas import pos
from tests.test_shorts import SP, c, mk


def bars15(closes, vols=None):
    vols = vols or [100] * len(closes)
    out = []
    for i, x in enumerate(closes):
        o = closes[i - 1] if i else x
        out.append({"t": engine.iso(T0 + timedelta(minutes=15 * i)), "o": o, "h": max(o, x) * 1.001,
                    "l": min(o, x) * 0.999, "c": x, "v": vols[i]})
    return out


FALLING = [100 - 0.5 * i for i in range(30)]          # slides from 100 to 85.5


def flush_snap(closes, vols=None, ret3=-0.2):
    return {"b15": bars15(closes, vols), "frac": 1.0, "ctx": {"ret3": ret3}}


# ---------- 3-day change in the market context
def test_ret3_uses_finished_days_only_and_flips_for_shorts():
    closes = [100.0] * 40 + [70.0]                     # day 40 crashes 30%; nobody may see it before it ends
    tl = context.Timeline(daily={"SOL/USD": days(closes)})
    assert tl.ctx("SOL/USD", D0 + timedelta(days=40, hours=12))["ret3"] == 0
    assert tl.ctx("SOL/USD", D0 + timedelta(days=41, hours=1))["ret3"] == pytest.approx(-0.3)
    assert flip_ctx({"ret3": -0.2})["ret3"] == pytest.approx(0.25)      # a 20% fall looks like a 25% rise upside down


# ---------- flush bounce
def test_flush_bounce_fires_on_a_turn_after_a_big_3_day_fall():
    m = flush_snap(FALLING + [86.5], [100] * 30 + [150])
    assert signals.flush_bounce(m, {"flush_pct": 0.15}) == pytest.approx(20.0)


def test_flush_bounce_stays_quiet_otherwise():
    p = {"flush_pct": 0.15}
    up = FALLING + [86.5]
    assert signals.flush_bounce(flush_snap(up, ret3=-0.10), p) is None             # fall too small
    assert signals.flush_bounce(flush_snap(up, ret3=None), p) is None              # no daily history: never trades
    assert signals.flush_bounce({"b15": bars15(up), "frac": 1.0}, p) is None      # no context at all
    assert signals.flush_bounce(flush_snap(FALLING + [85.0]), p) is None          # still falling
    assert signals.flush_bounce(flush_snap(FALLING + [95.0]), p) is None          # already bounced 11% off the low
    assert signals.flush_bounce(flush_snap(up, [100] * 30 + [50]), {**p, "fb_vol": 1.5}) is None   # no volume
    assert signals.flush_bounce(flush_snap(up[-10:]), p) is None                  # too little history


def test_flush_bounce_never_uses_candles_after_the_current_one():
    closes = FALLING + [86.5, 87.0, 86.0, 86.8]
    for k in range(21, len(closes)):
        wild = closes[:k] + [x * 3 for x in closes[k:]]                 # the future goes wild from candle k on
        for i in range(20, k):
            snap = lambda cl: {"b15": bars15(cl)[:i + 1], "frac": 1.0, "ctx": {"ret3": -0.2}}
            assert signals.flush_bounce(snap(closes), {}) == signals.flush_bounce(snap(wild), {})
    hits = [i for i in range(20, len(closes)) if signals.flush_bounce(
        {"b15": bars15(closes)[:i + 1], "frac": 1.0, "ctx": {"ret3": -0.2}}, {}) is not None]
    assert hits == [30, 31, 33]                                         # only the candles that turn up


def test_flush_bounce_trades_through_the_engine_and_as_a_short():
    s = {"id": "FB", "family": "flush_bounce", "check_every": 15, "set": {}}
    p = {**P, "flush_pct": 0.15, "max_positions": 1, "position_pct": 0.5}
    m = {"DOGE/USD": {"bid": 86.5, "ask": 86.6, "atr": 1.0, "trend": False, "frac": 1.0, "ctx": {"ret3": -0.2},
                      "b15": bars15(FALLING + [86.5]), "base": bars15([86.5])}}
    led = engine.fresh_book(p)
    t = engine.step(led, s, p, T0 + timedelta(hours=8), m, 0.0, True)
    assert t and t[0]["side"] == "buy"
    # the short mirror: a 25% 3-day rip that turns down
    rip = [100 + 0.5 * i for i in range(30)] + [113.5]
    ms = {"DOGE/USD": {"bid": 113.5, "ask": 113.6, "atr": 1.0, "trend": False, "frac": 1.0, "ctx": {"ret3": 0.25},
                       "b15": bars15(rip), "base": bars15([113.5])}}
    led = engine.fresh_book(SP)
    t = engine.step(led, s, {**SP, "flush_pct": 0.15, "max_positions": 1, "position_pct": 0.5},
                    T0 + timedelta(hours=8), ms, 0.0, True)
    assert t and t[0]["side"] == "short"


def test_random_flush_ideas_get_their_own_multi_day_exits():
    found = []
    for d in range(1, 29):
        found += [x for x in manage.make_candidates(f"2026-11-{d:02d}", set()) if x["family"] == "flush_bounce"]
    assert len(found) >= 10
    for x in found:
        st = x["set"]
        assert set(st) <= set(P) | EXTRA_SETTINGS and x["about"]
        assert st["trail_start_r"] == 99 and st["take_profit_r"] >= 1.5 and st["time_stop_hours"] >= 24   # 24: review 2026-12-11
        assert 0.08 <= st["flush_pct"] <= 0.25


# ---------- breakeven stop
def test_breakeven_moves_the_stop_to_entry_after_1r_and_exits_there():
    p = {**P, "breakeven_r": 1.0, "breakeven_lock": 0.003, "trail_start_r": 99}
    ps = pos()                                                          # entry 100, stop 95: risk 5%
    assert manage_position(ps, [bar(1, 100, 104, 99, 103)], 1.0, T0 + timedelta(minutes=30), p) is None
    assert ps["stop"] == 95                                             # up 4%: not yet 1R
    assert manage_position(ps, [bar(2, 103, 106, 102, 105)], 1.0, T0 + timedelta(minutes=45), p) is None
    assert ps["stop"] == pytest.approx(100.3)
    ex = manage_position(ps, [bar(3, 105, 105, 99, 100)], 1.0, T0 + timedelta(minutes=60), p)
    assert ex == {"price": pytest.approx(100.3), "reason": "stop"}


def test_contest_rules_have_no_breakeven_stop():
    assert "breakeven_r" not in P
    ps = pos()
    p = {**P, "trail_start_r": 99}
    manage_position(ps, [bar(1, 100, 106, 99, 105)], 1.0, T0 + timedelta(minutes=30), p)
    assert ps["stop"] == 95


def test_breakeven_works_for_shorts():
    s = {"id": "S", "family": "random", "check_every": 5, "set": {}}
    p = {**SP, "rand_pct": 1.0, "breakeven_r": 1.0, "trail_start_r": 99, "max_positions": 1}
    led = engine.fresh_book(p)
    engine.step(led, s, p, T0, mk([c(0, 100, 100.2, 99.8, 100)]), 0.0, True)
    entry = led.positions["DOGE/USD"]["entry"]
    assert engine.step(led, s, p, T0 + timedelta(minutes=5), mk([c(1, 100, 100, 94, 95)], 95), 0.0, False) == []
    assert led.positions["DOGE/USD"]["stop"] < entry                   # stop moved down to just under the entry
    t = engine.step(led, s, p, T0 + timedelta(minutes=10), mk([c(2, 95, 101, 95, 100.5)], 100.5), 0.0, False)
    assert t and t[0]["side"] == "cover" and t[0]["reason"] == "stop" and t[0]["pnl"] > -1.0


# ---------- 2-year rescues and making room
def _st(i, added="2026-12-01", **kw):
    return {"id": i, "name": i, "status": "active", "added": added, "family": "breakout", "check_every": 15, "set": {}, **kw}


def test_making_room_never_retires_controls_and_ignores_a_few_hours_of_live_noise():
    strategies = [_st("A"), _st("Y"), _st("Z"), _st("B"), _st("C"), _st("NEW", added="2026-12-08")]
    past = {"A": {"return_pct": -60}, "Y": {"return_pct": -50}, "Z": {"return_pct": -70}, "B": {"return_pct": 5},
            "C": {"return_pct": -10}, "NEW": {"return_pct": -90}}
    live = {"B": {"return_pct": -9, "closed": 2}, "C": {"return_pct": 3, "closed": 2}}
    assert manage.weakest(strategies, live, past, "2026-12-09")["id"] == "C"     # 2 live trades: the 90-day test decides
    live["B"]["closed"] = 10
    live["B"]["return_pct"] = -30
    assert manage.weakest(strategies, live, past, "2026-12-09")["id"] == "B"     # enough live trades: live decides


def test_rescues_make_room_in_a_full_lab(monkeypatch):
    monkeypatch.setattr(manage, "MAX_ACTIVE", 4)
    doc = {"strategies": [_st("A"), _st("Y"), _st("B"), _st("C")]}
    past = {"B": {"return_pct": -20}, "C": {"return_pct": 4}}
    rs = {**_st("RS120901", added="2026-12-09"), "origin": "rescue", "about": "rescued"}
    ch = manage.add_rescued(doc, [rs], past, None, "2026-12-09")
    st = {s["id"]: s["status"] for s in doc["strategies"]}
    assert st == {"A": "active", "Y": "active", "B": "retired", "C": "active", "RS120901": "active"}
    assert [c["action"] for c in ch] == ["retired", "added"]
