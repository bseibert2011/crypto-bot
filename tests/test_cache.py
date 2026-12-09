from datetime import datetime, timedelta, timezone

from bot.lab import cache

T0 = datetime(2026, 12, 1, tzinfo=timezone.utc)


def bar(i):
    return {"t": (T0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "c": float(i)}


def test_second_run_downloads_only_the_new_candles(tmp_path, monkeypatch):
    monkeypatch.setattr(cache, "DIR", tmp_path)
    calls = []

    def fetch(data, syms, start, end, tf):
        calls.append(start)
        n0 = int((start - T0).total_seconds() // 300)
        n1 = int((end - T0).total_seconds() // 300)
        return {syms[0]: [bar(i) for i in range(max(0, n0), n1)]}

    end1 = T0 + timedelta(days=2)
    a = cache.bars(None, ["X/USD"], T0, end1, "5Min", fetch, 5)
    end2 = end1 + timedelta(hours=1)
    b = cache.bars(None, ["X/USD"], T0 + timedelta(hours=1), end2, "5Min", fetch, 5)
    assert calls[0] == T0 and calls[1] > end1 - timedelta(minutes=30)
    assert len(a["X/USD"]) == 576 and len(b["X/USD"]) == 576 and b["X/USD"][-1]["c"] == 587.0
