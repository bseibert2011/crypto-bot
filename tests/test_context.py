from datetime import datetime, timedelta, timezone

from bot.lab import context, engine, sessions, signals
from bot.lab.shorts import flip_ctx
from tests.test_core import P
from tests.test_shorts import SP, T0, c

D0 = datetime(2026, 1, 1, tzinfo=timezone.utc)


def days(closes, start=D0):
    return [{"t": (start + timedelta(days=i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": x, "h": x * 1.01, "l": x * 0.99,
             "c": x, "v": 1} for i, x in enumerate(closes)]


def test_daily_numbers_use_finished_days_only():
    closes = [100.0] * 60 + [200.0]                       # day 60 jumps; nobody may see it before it ends
    tl = context.Timeline(daily={"SOL/USD": days(closes)})
    during = D0 + timedelta(days=60, hours=12)
    after = D0 + timedelta(days=61, hours=1)
    assert tl.ctx("SOL/USD", during)["ret7"] == 0
    assert tl.ctx("SOL/USD", after)["ret7"] == 1.0
    assert tl.ctx("SOL/USD", after)["dhigh20"] > 0      # a new 20-day high, seen the next day


def test_rank_strongest_is_one_and_weakest_zero():
    daily = {"A/USD": days([100.0] * 10 + [130.0] * 5), "B/USD": days([100.0] * 15), "C/USD": days([100.0] * 10 + [80.0] * 5)}
    tl = context.Timeline(daily=daily)
    now = D0 + timedelta(days=15, hours=1)
    assert tl.ctx("A/USD", now)["rank7"] == 1.0
    assert tl.ctx("B/USD", now)["rank7"] == 0.5
    assert tl.ctx("C/USD", now)["rank7"] == 0.0


def test_funding_and_fear_greed_lookup_without_peeking():
    t = D0 + timedelta(hours=5)
    tl = context.Timeline(funding={"SOL/USD": [(t, 0.0001, 0.002)]}, fng=[("2026-01-01", 12), ("2026-01-02", 80)])
    assert tl.ctx("SOL/USD", t - timedelta(minutes=1))["funding"] is None
    assert tl.ctx("SOL/USD", t + timedelta(hours=1))["funding"] == 0.0001
    assert tl.ctx("SOL/USD", t + timedelta(hours=4))["funding"] is None    # too old to trust
    assert tl.ctx("SOL/USD", t)["fng"] == 12


def test_regime_bands():
    assert context.regime(0.05) == "up" and context.regime(-0.05) == "down" and context.regime(0.01) == "chop"
    assert context.regime(None) is None


def test_flip_ctx_turns_the_market_upside_down():
    f = flip_ctx({"funding": 0.0001, "fng": 90, "rank7": 0.9, "dhigh20": 0.05, "dlow20": 0.3, "ret7": 1.0})
    assert f["funding"] == -0.0001 and f["fng"] == 10 and abs(f["rank7"] - 0.1) < 1e-9
    assert f["ret7"] == -0.5 and f["dhigh20"] < 0 and f["dlow20"] < 0


def up_bars():
    return [c(0, 100, 101, 99, 100), c(1, 100, 102, 99.5, 101.5)]


def test_new_families_fire_only_on_their_setup():
    m = {"b15": up_bars(), "ctx": {"dhigh20": 0.01, "ma50": 0.1, "btc_regime": 0.05, "rank7": 0.95, "ret7": 0.2,
                                   "funding": -0.0001, "fng": 10}}
    for fam in ("trend_daily", "strength", "crowded_fade", "fear_buy"):
        assert signals.FAMILIES[fam](m, {}) is not None, fam
    calm = {"b15": up_bars(), "ctx": {"dhigh20": -0.1, "ma50": 0.1, "rank7": 0.3, "ret7": 0.2, "funding": 0.00001, "fng": 55}}
    for fam in ("trend_daily", "strength", "crowded_fade", "fear_buy"):
        assert signals.FAMILIES[fam](calm, {}) is None, fam
    assert signals.FAMILIES["fear_buy"]({"b15": up_bars()}, {}) is None          # no context: never trades


def market(btc_regime):
    return {"DOGE/USD": {"bid": 100.0, "ask": 100.1, "atr": 2.0, "trend": False, "frac": 1.0,
                         "b15": [c(0, 100, 100, 100, 100)], "base": [c(0, 100, 100.2, 99.8, 100)]},
            "BTC/USD": {"bid": 1.0, "ask": 1.0, "atr": 0.0, "trend": False, "frac": 1.0, "b15": [], "base": [],
                        "ctx": {"btc_regime": btc_regime}}}


def test_regime_gate_skips_the_wrong_market_mood_and_records_it():
    s = {"id": "R", "family": "random", "check_every": 5, "set": {}}
    p = {**P, "rand_pct": 1.0, "regime": ["up"], "max_positions": 1}
    led = engine.fresh_book(p)
    assert engine.step(led, s, p, T0, market(-0.1), 0.0, True) == []
    t = engine.step(led, s, p, T0, market(0.1), 0.0, True)
    assert t and t[0]["regime"] == "up"


def test_learned_moods_judged_on_later_days():
    cut = datetime(2026, 2, 1, tzinfo=timezone.utc)
    trades = []
    for i in range(8):
        for mood, pnl in (("up", 5.0), ("down", -5.0)):
            ts = (cut - timedelta(days=20 - i)).isoformat()
            trades += [{"ts": ts, "symbol": f"{mood}{i}", "side": "buy", "regime": mood},
                       {"ts": ts, "symbol": f"{mood}{i}", "side": "sell", "pnl": pnl, "held_hours": 0}]
    later = (cut + timedelta(days=2)).isoformat()
    trades += [{"ts": later, "symbol": "x", "side": "buy", "regime": "up"},
               {"ts": later, "symbol": "x", "side": "sell", "pnl": 3.0, "held_hours": 0},
               {"ts": later, "symbol": "y", "side": "buy", "regime": "down"},
               {"ts": later, "symbol": "y", "side": "sell", "pnl": -4.0, "held_hours": 0}]
    rep = sessions.mood_report(trades, cut)
    assert sessions.pick_moods(rep) == ["up"]
    assert sessions.mood_check_pnl(trades, cut, ["up"]) == 3.0
    assert sessions.mood_check_pnl(trades, cut) == -1.0


def test_early_signs_use_context_and_treat_missing_numbers_as_no_signal():
    from tests.test_moves import coin
    b = coin(2)[144:231]
    p = {"conds": [["funding", -1.0, 0.0]]}
    assert signals.early_signs({"b15": b, "frac": 1.0}, p) is None                       # no funding known
    assert signals.early_signs({"b15": b, "frac": 1.0, "ctx": {"funding": -0.001}}, p) is not None
    assert signals.early_signs({"b15": b, "frac": 1.0, "ctx": {"funding": 0.001}}, p) is None
