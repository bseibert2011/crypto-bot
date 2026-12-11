"""Idea rescuer, 2026-12-11: fixes to the idea pipeline and to how the 90-day test judges exits."""
from datetime import datetime, timedelta, timezone

from bot.lab import backtest
from bot.lab import pipeline as PL
from bot.lab.manage import fingerprint
from bot.lab.shorts import judge_exit
from tests.test_core import P
from tests.test_lab import market  # noqa: F401 - the shared 90-day price fixture
from tests.test_pipeline import BASE, _r

T0 = datetime(2026, 12, 1, 12, 0, tzinfo=timezone.utc)


def _bar(i, o, h, l, c):
    return {"t": (T0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": h, "l": l, "c": c, "v": 1}


# ---------- exits of shorts are judged too (on upside-down prices)

def test_a_cover_followed_by_a_further_fall_was_too_early():
    cover = {"ts": T0.isoformat(), "symbol": "SOL/USD", "side": "cover", "price": 100.0, "entry": 110.0,
             "first_stop": 115.5, "reason": "trail"}                       # risk 5%: entry 110, stop 5% above it
    falls = [_bar(i, 100 - i, 100 - i + 0.5, 100 - i - 0.5, 100 - i - 0.2) for i in range(12)]
    assert judge_exit(cover, falls, T0 + timedelta(days=2))["verdict"] == "sold too early"
    rises = [_bar(i, 100 + i, 100 + i + 0.5, 100 + i - 0.5, 100 + i + 0.2) for i in range(12)]
    assert judge_exit(cover, rises, T0 + timedelta(days=2))["verdict"] == "good exit"


def test_a_long_sale_is_judged_as_before():
    from bot import afterexit
    sell = {"ts": T0.isoformat(), "symbol": "SOL/USD", "side": "sell", "price": 100.0, "entry": 95.0, "first_stop": 90.0}
    bars = [_bar(i, 100 + i, 100 + i + 0.5, 100 + i - 0.5, 100 + i) for i in range(12)]
    now = T0 + timedelta(days=2)
    assert judge_exit(sell, bars, now) == afterexit.judge(sell, bars, now)


def test_the_90_day_test_judges_short_exits_and_counts_trades_per_half(market):
    v = [{"id": "SH", "name": "random short", "family": "random", "check_every": 15,
          "set": {"side": "short", "rand_pct": 0.05, "rand_seed": 3, "time_stop_hours": 6, "time_stop_min_gain": 1.0}}]
    r = backtest.run_backtest(market, P, variants=v)["results"][0]
    covers = r["closed"]
    assert covers > 0 and r["exits"]["judged"] > 0                  # before: always 0 for shorts
    assert r["first_half_closed"] + r["second_half_closed"] == covers


# ---------- the quick test and market-state gates

def test_a_gated_fix_that_sat_out_a_half_can_pass():
    r = {**_r(ret=25, n=69, pf=1.56, h1=25.1, h2=0.0), "first_half_closed": 69, "second_half_closed": 0}
    assert not PL.quick_pass(r)                                      # no gate: both halves must make money
    assert PL.quick_pass(r, gate=True)
    traded = {**r, "second_half_closed": 12}                         # it traded that half and made nothing: a fail
    assert not PL.quick_pass(traded, gate=True)
    lost = {**r, "second_half_pct": -3.0, "second_half_closed": 3}  # a few trades that lost 3% aren't "sat out"
    assert not PL.quick_pass(lost, gate=True)
    unknown = {k: v for k, v in r.items() if k != "second_half_closed"}
    assert not PL.quick_pass(unknown, gate=True)                     # older results without trade counts: as before
    assert not PL.quick_pass({**r, "first_half_pct": -1.0}, gate=True)   # the half it traded must make money


def test_which_settings_count_as_a_market_state_gate():
    assert PL.gated({"when": [["btc_regime", 0.03, 1e18]]}) and PL.gated({"states": ["bull"]}) and PL.gated({"regime": ["up"]})
    assert not PL.gated({"when": [["funding", -1, 0]]}) and not PL.gated({}) and not PL.gated(None)


def test_update_uses_the_gate_of_the_fix():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    fixes = PL.queue(st, "2026-12-11", set(), [{"id": "g1", "root": "S1", "what": "only in an uptrend",
                                                 "set": {"when": [["btc_regime", 0.03, 1e18]]}}], set(), fingerprint)
    sat = {**_r(ret=20, n=50, pf=1.6, h1=20, h2=0.0, g=1.5), "first_half_closed": 50, "second_half_closed": 0}
    past = {f["id"]: _r(g=0.9) for f in fixes}
    past[fixes[0]["id"]] = sat
    assert PL.update(st, past, 0.0, "2026-12-11") == [("S1", fixes[0]["id"])]
    res = st["ideas"]["S1"]["fixes"][0]["result"]
    assert res["half_trades"] == [50, 0] and res["halves"] == [20, 0.0]


# ---------- fix ids are never reused, and live-only ideas don't wait for a test that never comes

def test_fix_ids_are_not_reused_by_a_second_run_the_same_day():
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    PL.enter(st, {**BASE, "id": "S2"}, _r(g=0.9), 0.0, "2026-12-10", "retired")
    first = PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)
    PL.update(st, {f["id"]: _r(g=0.9) for f in first if f["root"] == "S1"}, 0.0, "2026-12-11")   # S2's still waiting
    second = PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)                           # same day, run 2
    assert second and not {f["id"] for f in first} & {f["id"] for f in second}


def test_live_only_ideas_are_listed_but_take_no_test_slots(tmp_path):
    st = {"ideas": {}}
    sm = {"id": "SM1", "name": "Follow top traders", "family": "smart_money", "check_every": 1, "set": {"sm_traders": 1}}
    c = {"id": "C", "name": "Current bot, looks every 1 min", "family": "breakout", "check_every": 1, "set": {}}
    assert not PL.enter(st, sm, None, 0.0, "2026-12-11", "retired")
    assert not PL.enter(st, c, None, 0.0, "2026-12-11", "retired")
    assert st["ideas"]["SM1"]["status"] == "live only" and PL.queue(st, "2026-12-12", set(), [], set(), fingerprint) == []
    old = {"ideas": {"C": {**st["ideas"]["C"], "status": "reviewing", "round": 1,      # queued before this fix
                           "fixes": [{"round": 1, "what": "read 1-hour candles", "id": "RV26121126", "result": None,
                                      "queued": "2026-12-11", "changes": {"chart": 60}}]}}}
    assert PL.queue(old, "2026-12-12", set(), [], set(), fingerprint) == []
    i = old["ideas"]["C"]
    assert i["status"] == "live only" and i["fixes"][0]["result"] == "can't be tested on past prices"
    PL.write(old, tmp_path)
    assert "Live only" in (tmp_path / "README.md").read_text()


def test_new_ideas_get_their_first_look_before_old_ones_get_another_round(monkeypatch):
    monkeypatch.setattr(PL, "MAX_FIXES_PER_DAY", PL.PER_ROUND)
    st = {"ideas": {}}
    PL.enter(st, BASE, _r(g=0.9), 0.0, "2026-12-10", "retired")
    PL.update(st, {f["id"]: _r(g=0.9) for f in PL.queue(st, "2026-12-11", set(), [], set(), fingerprint)}, 0.0, "2026-12-11")
    PL.enter(st, {**BASE, "id": "S7"}, _r(g=0.9), 0.0, "2026-12-11", "retired")
    got = PL.queue(st, "2026-12-12", set(), [], set(), fingerprint)
    assert {f["root"] for f in got} == {"S7"} and st["ideas"]["S1"]["round"] == 1
