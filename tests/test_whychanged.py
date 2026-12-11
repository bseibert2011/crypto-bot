from datetime import datetime, timedelta, timezone

from bot.lab import whychanged as W


def _h(path, start=datetime(2024, 3, 4, 14, tzinfo=timezone.utc)):     # 14:00 UTC = 9 AM Eastern (Monday)
    out, px = [], 100.0
    for i, r in enumerate(path):
        o, px = px, px * (1 + r)
        out.append({"t": (start + timedelta(hours=i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": o, "h": max(o, px),
                    "l": min(o, px), "c": px, "v": 1.0})
    return out


def test_a_rise_that_fades_is_measured_from_the_close_of_the_rising_hour():
    path = [0.0, 0.02] + [-0.001] * 60                   # the 10-11 AM Eastern candle rises 2%, then it drifts down
    res = W.study({"BTC/USD": _h(path)})
    y = res[2024]
    assert y["rises"] == 1 and y["open_hour_n"] == 1
    assert abs(y["open_hour_48h"] - ((0.999 ** 48) - 1)) < 1e-9 and y["after_rise_down48"] == 1.0


def test_xrp_gap_is_left_out():
    path = [0.0, 0.02] + [0.0] * 60
    res = W.study({"XRP/USD": _h(path, datetime(2022, 3, 7, 14, tzinfo=timezone.utc))})
    assert res == {} or res.get(2022, {}).get("rises", 0) == 0
