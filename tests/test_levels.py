from datetime import datetime, timedelta, timezone

from bot.lab import manage, signals
from bot.lab.variants import EXTRA_SETTINGS
from tests.test_core import P

T0 = datetime(2026, 1, 1, tzinfo=timezone.utc)


def _bars(path, vols=None):
    out = []
    for i, (o, h, l, c) in enumerate(path):
        out.append({"t": (T0 + timedelta(hours=i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": h, "l": l, "c": c,
                    "v": (vols or {}).get(i, 10.0)})
    return out


def _wave(lows_at, level=100.0, top=106.0, n=40):
    """A price that falls to `level` at the given candles and rallies to `top` in between."""
    path = []
    for i in range(n):
        d = min(abs(i - k) for k in lows_at)
        mid = level + min(d, 6) / 6 * (top - level)
        path.append((mid + 0.2, mid + 0.5, mid - 0.0 if d else level, mid))
    return path


def _m(b):
    return {"b15": b, "frac": 1.0}


def test_triple_bottom_fires_on_the_third_test_and_turn_up():
    path = _wave([10, 24], n=37) + [(101.0, 101.2, 100.3, 100.5), (100.4, 101.5, 100.05, 101.4)]
    p = {"lvl_mode": "bottom", "lvl_touches": 3, "lvl_swing": 3, "lvl_tol": 0.01, "lvl_look": 60, "lvl_rally": 0.03}
    assert signals.levels(_m(_bars(path)), p) == 3.0
    assert signals.levels(_m(_bars(path[:-1])), p) is None                    # not turning up yet
    assert signals.levels(_m(_bars(path)), {**p, "lvl_touches": 4}) is None     # only 2 earlier bottoms


def test_no_bottom_without_a_real_rally_between():
    path = _wave([10, 24], top=101.0, n=37) + [(101.0, 101.2, 100.3, 100.5), (100.4, 101.5, 100.05, 101.4)]
    p = {"lvl_mode": "bottom", "lvl_touches": 3, "lvl_swing": 3, "lvl_tol": 0.01, "lvl_rally": 0.03}
    assert signals.levels(_m(_bars(path)), p) is None


def test_neckline_break_after_a_double_bottom():
    path = _wave([10, 24], n=30) + [(104.0, 105.5, 103.8, 105.2), (105.2, 107.5, 105.0, 107.2)]
    p = {"lvl_mode": "neckline", "lvl_touches": 2, "lvl_swing": 3, "lvl_tol": 0.01, "lvl_rally": 0.03, "lvl_recent": 24}
    assert signals.levels(_m(_bars(path)), p) == 2.0


def test_resistance_break_and_retest():
    flip = lambda path: [(200 - o, 200 - l, 200 - h, 200 - c) for o, h, l, c in path]   # tops at 100 from bottoms
    tops = flip(_wave([10, 24], level=100.0, top=106.0, n=30))                         # highs touch 100 twice
    brk = tops + [(97.0, 100.6, 96.8, 100.5), (100.5, 101.6, 100.4, 101.5)]
    p = {"lvl_mode": "break", "lvl_touches": 2, "lvl_swing": 3, "lvl_tol": 0.008, "lvl_vol": 1.0}
    assert signals.levels(_m(_bars(brk[:-1], vols={30: 30.0})), p) == 2.0               # the breaking candle
    assert signals.levels(_m(_bars(brk[:-1])), {**p, "lvl_vol": 2.0}) is None           # no volume
    assert signals.levels(_m(_bars(brk, vols={30: 30.0})), p) is None                   # one candle later: already broken
    rt = brk + [(101.5, 101.6, 100.6, 100.9), (100.9, 101.8, 100.3, 101.7)]
    q = {**p, "lvl_mode": "retest", "lvl_recent": 12}
    assert signals.levels(_m(_bars(rt)), q) == 2.0


def test_swings_never_use_unfinished_neighbours():
    b = _bars(_wave([36], n=40))
    assert 36 not in signals._swings(b, 4, True)           # only 3 candles after it: not a swing yet


def test_level_ideas_are_valid_long_and_short():
    import random
    for mode in manage.LEVEL_WORDS:
        s = manage.levels_strategy(random.Random(mode), "S1", "2026-12-10", mode=mode)
        assert s["family"] == "levels" and set(s["set"]) <= set(P) | EXTRA_SETTINGS and s["about"]
    cands = sum((manage.make_candidates(f"2026-12-{d:02d}", set()) for d in range(10, 20)), [])
    lv = [c for c in cands if c["family"] == "levels"]
    assert lv and any(c["set"].get("side") == "short" for c in lv) and any(c["set"].get("side") != "short" for c in lv)


def test_levels_can_be_drawn_on_a_bigger_chart():
    # the level comes from the daily candles in m["_lvl"]; the entry candle is the strategy's own chart
    daily = _bars(_wave([10, 24], n=37))
    entry = _bars([(101.0, 101.2, 100.6, 101.0)] * 21 + [(101.0, 101.2, 100.3, 100.5), (100.4, 101.5, 100.05, 101.4)])
    p = {"lvl_mode": "bottom", "lvl_touches": 3, "lvl_swing": 3, "lvl_tol": 0.01, "lvl_rally": 0.03, "lvl_chart": 1440}
    assert signals.levels({"b15": entry, "frac": 1.0, "_lvl": daily}, p) == 3.0
    assert signals.levels({"b15": entry, "frac": 1.0, "_lvl": daily[:12]}, p) is None    # not enough daily history


def test_live_style_daily_candles_feed_the_daily_chart():
    from bot.lab import engine
    days = _bars([(100.0 + i, 101.0 + i, 99.0 + i, 100.5 + i) for i in range(30)])
    for i, d in enumerate(days):
        d["t"] = (T0 + timedelta(days=i)).strftime("%Y-%m-%dT00:00:00Z")
    now = T0 + timedelta(days=30, hours=3)
    v = engine.chart_view({"_1d": days, "_1h": [], "_done": [], "b15": [], "atr": 1.0}, 1440, now, {"atr_period": 14})
    assert [b["c"] for b in v["b15"][-3:]] == [b["c"] for b in days[-3:]]


def test_shorts_see_the_bigger_chart_upside_down_too():
    from bot.lab.shorts import mirror
    daily = _bars(_wave([10, 24], n=37))
    m, _, _ = mirror({"b15": daily, "base": [], "_lvl": daily}, None, None)
    assert m["_lvl"] == m["b15"] and m["_lvl"][0]["h"] == 1 / daily[0]["l"]
