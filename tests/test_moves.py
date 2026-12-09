import random
from datetime import datetime, timedelta, timezone

from bot.lab import moves, signals

T0 = datetime(2026, 9, 1, tzinfo=timezone.utc)


def coin(seed, n=4000, planted=True):
    """15-min candles. If planted: every ~40 candles volume triples for 2 candles, then the price jumps 5%."""
    r, px, out = random.Random(seed), 1.0, []
    for i in range(n):
        phase = i % 40
        v = 100 * r.uniform(0.8, 1.2)
        d = r.gauss(0, 0.004)
        if planted and phase in (30, 31):
            v *= 3
        if planted and phase == 32:
            d = 0.05
        o, c = px, px * (1 + d)
        out.append({"t": (T0 + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o,
                    "h": max(o, c) * 1.001, "l": min(o, c) * 0.999, "c": c, "v": v})
        px = c
    return out


def test_study_finds_a_planted_early_sign_and_confirms_it_on_unseen_days():
    res = moves.study({"BTC/USD": coin(1, planted=False), "AAA/USD": coin(2), "BBB/USD": coin(3)})
    assert res["confirmed"]
    signs = {c[0] for x in res["confirmed"] for c in x["conds"]}
    assert signs & {"vol_ratio", "vol_trend"}
    top = res["confirmed"][0]
    assert top["jump_lift_check"] >= 1.3 and top["n_check"] >= moves.MIN_CHECK


def test_pure_noise_confirms_nothing():
    res = moves.study({f"C{i}/USD": coin(10 + i, planted=False) for i in range(3)})
    assert res["confirmed"] == []


def test_features_only_use_the_past():
    b = coin(5)
    w = b[100:157]
    f1 = moves.features(w)
    w2 = [dict(x) for x in w]
    assert moves.features(w2) == f1
    assert moves.features(w[:-1] + [{**w[-1], "t": w[-1]["t"]}]) == f1
    assert moves.features(w[:40]) is None


def test_early_signs_strategy_uses_the_same_measurements():
    b = coin(2)
    w = b[200 - 56:231]                               # ends on a high-volume candle
    f = moves.features(w)
    conds = [["vol_ratio", f["vol_ratio"] - 0.01, 1e18]]
    m = {"b15": w, "frac": 1.0, "btc_4h": None}
    assert signals.early_signs(m, {"conds": conds}) is not None
    assert signals.early_signs(m, {"conds": [["vol_ratio", f["vol_ratio"] + 1, 1e18]]}) is None


def test_report_is_plain_english(tmp_path):
    res = moves.study({"BTC/USD": coin(1, planted=False), "AAA/USD": coin(2), "BBB/USD": coin(3)})
    moves.write_report(res, tmp_path)
    txt = (tmp_path / "README.md").read_text()
    assert "Confirmed early signs" in txt and "volume" in txt
    assert moves.describe([["mom_1h", -1e18, 0.02]]) == "price change over the last hour under +2.0%"


def test_daily_job_turns_confirmed_signs_into_strategies():
    from bot.lab import manage
    res = moves.study({"BTC/USD": coin(1, planted=False), "AAA/USD": coin(2), "BBB/USD": coin(3)})
    out = manage.from_study(res, "2026-12-08", set(), set())
    assert out and all(o["family"] == "early_signs" and o["id"].startswith("M1208") for o in out)
    again = manage.from_study(res, "2026-12-08", {o["id"] for o in out}, {manage.fingerprint(o) for o in out})
    assert not {manage.fingerprint(o) for o in again} & {manage.fingerprint(o) for o in out}       # never a copy
    assert not {o["id"] for o in again} & {o["id"] for o in out}


def test_drop_signs_are_described_in_real_price_terms():
    # measured upside down: "+1.1% over 4 hours" there is a ~1.1% FALL in real prices
    assert moves.describe([["mom_4h", 0.011, 1e18]], flipped=True) == "price change over the last 4 hours under -1.1%"
    assert moves.describe([["rsi", 64, 1e18]], flipped=True).endswith("under 36")
    assert moves.describe([["green_run", 2, 1e18]], flipped=True) == "down candles in a row 2 or more"
    assert moves.describe([["vol_ratio", 1.5, 1e18]], flipped=True) == moves.describe([["vol_ratio", 1.5, 1e18]])


def test_calendar_measurements_know_month_ends_and_new_york_time():
    c = moves.calendar("2026-12-31T20:45:00Z")
    assert c == {"weekday": 3.0, "dom": 31.0, "days_to_month_end": 0.0, "et_hour": 15.0}         # Thursday, 3:45 PM EST
    assert moves.calendar("2026-07-14T20:00:00Z")["et_hour"] == 16.0                               # 4 PM EDT
    assert moves.calendar("2026-02-27T00:00:00Z")["days_to_month_end"] == 1.0
    assert moves.calendar("2028-02-28T00:00:00Z")["days_to_month_end"] == 1.0                      # leap year
    f = moves.features(coin(5)[100:157])
    assert set(moves.CAL_FEATURES) <= set(f)


def test_study_tests_calendar_measurements_in_fixed_groups():
    r = random.Random(7)
    rows = []
    for i in range(6000):
        t = T0 + timedelta(minutes=15 * i)
        d = moves.calendar(engine_iso(t))
        jump = r.random() < (0.3 if d["weekday"] == 4 else 0.05)                   # Fridays jump more
        rows.append((engine_iso(t), d, jump, r.random() < 0.05))
    res = moves.study_rows(rows, keys=moves.CAL_FEATURES)
    assert [["weekday", 4, 5]] in [c["conds"] for c in res["confirmed"]]
    assert all(c["conds"][0][1] in (-1e18, 1, 2, 3, 4, 5) for c in res["singles"] if c["conds"][0][0] == "weekday")
    assert moves.describe([["days_to_month_end", -1e18, 1]]) == "days left in the month (0 = last day, UTC) under 1"


def engine_iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")
