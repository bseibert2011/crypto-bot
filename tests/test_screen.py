from datetime import datetime, timedelta, timezone

from bot.lab import manage, moves, screen

T0 = datetime(2026, 9, 1, tzinfo=timezone.utc)


def b15(closes, start=T0):
    out = []
    for i, c in enumerate(closes):
        o = closes[i - 1] if i else c
        out.append({"t": (start + timedelta(minutes=15 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o,
                    "h": max(o, c) * 1.001, "l": min(o, c) * 0.999, "c": c, "v": 100.0})
    return out


def test_first_touch_counts_the_stop_first():
    up = [{"h": 1.07, "l": 0.99}]
    assert moves._first_touch(1.0, up, 0.06, 0.04)
    assert not moves._first_touch(1.0, [{"h": 1.07, "l": 0.95}], 0.06, 0.04)       # both in one candle: the stop


def test_samples_mark_long_and_short_chances():
    flat = [100.0] * 60
    rise = flat + [100 + 0.6 * i for i in range(1, 40)] + [124.0] * 100            # +24%: far past 1.5x a 4-12% stop
    fall = flat + [100 - 0.6 * i for i in range(1, 40)] + [76.0] * 100
    rows = moves.samples_r({"UP/USD": b15(rise), "DN/USD": b15(fall)}, every=1)
    first = {s: next(r for r in rows if r[4] == s and r[0] == b15(rise)[57]["t"]) for s in ("UP/USD", "DN/USD")}
    assert first["UP/USD"][2] and not first["UP/USD"][3]
    assert first["DN/USD"][3] and not first["DN/USD"][2]
    cells = screen.daily(rows)
    assert cells[("UP/USD", "2026-09-01")] == (True, False)


def test_daily_candles_and_weekly_chances():
    closes = [100.0 * (1.0005 ** i) for i in range(96 * 30)] + [150.0] * (96 * 10)      # slow rise then a jump
    d = screen.days_of(b15(closes))
    assert len(d) >= 39 and d[0]["t"] == "2026-09-01"
    rows = screen.weekly_rows({"X/USD": b15(closes)})
    assert any(r[2] for r in rows) and all(r[4] == "X/USD" for r in rows)
    wk = screen.weekly(rows)
    assert any(v[0] for v in wk.values())


def test_screen_strategies_sell_at_one_and_a_half_r():
    res = {"confirmed": [{"conds": [["ret7", 0.05, 1e18]], "jump_lift_learn": 2.0, "jump_lift_check": 1.8}],
           "move_pct": 0.0, "within_min": 1440}
    out = manage.from_study(res, "2026-12-08", set(), set(), top=1, mode="week")
    assert out[0]["id"].startswith("V") and out[0]["set"]["take_profit_r"] == 1.5 and out[0]["set"]["time_stop_hours"] == 168
    out = manage.from_study(res, "2026-12-08", set(), set(), top=1, side="short", mode="day")
    assert out[0]["id"].startswith("Q") and out[0]["set"]["side"] == "short" and out[0]["set"]["time_stop_hours"] == 24


def test_report_is_written(tmp_path):
    rows = [("2026-09-01T10:00:00Z", {}, True, False, "X/USD"), ("2026-09-02T11:00:00Z", {}, False, True, "Y/USD")]
    screen.write(tmp_path, screen.daily(rows), screen.weekly(rows), screen.hours(rows), {}, {}, {}, {})
    txt = (tmp_path / "README.md").read_text()
    assert "opportunity screen" in txt and "| 2026-09-01 | 1 | 1 (100%) | 0 (0%) |" in txt
