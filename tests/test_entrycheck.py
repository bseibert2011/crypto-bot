from datetime import datetime, timedelta, timezone

from bot import entrycheck as ec

T = datetime(2026, 12, 7, 12, 0, tzinfo=timezone.utc)
BUY = {"ts": T.isoformat(), "symbol": "DOGE/USD", "side": "buy", "price": 1.0, "stop": 0.95}     # R = 5%: half = 2.5%
DONE = T + timedelta(hours=5)


def c(i, h, l, step=15):
    return {"t": (T + timedelta(minutes=step * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": 1.0, "h": h, "l": l, "c": (h + l) / 2}


def test_rose_first_is_good_timing():
    r = ec.judge(BUY, [c(0, 1.03, 0.99), c(1, 1.0, 0.96)], DONE)
    assert r["verdict"] == ec.GOOD and r["rose_pct"] == 3.0 and r["cheaper_pct"] == -4.0


def test_dip_first_after_a_run_up_is_late():
    hist = [c(-4, 0.95, 0.94), c(-2, 0.99, 0.97)]                 # ran up from 0.94: 6.4% > R
    r = ec.judge(BUY, hist + [c(0, 1.01, 0.97), c(2, 1.1, 1.0)], DONE)
    assert r["verdict"] == ec.LATE and r["run_up_pct"] == 6.38 and r["minutes_to_low"] == 0


def test_dip_first_without_run_up_means_we_could_have_waited():
    r = ec.judge(BUY, [c(-3, 1.0, 0.99), c(1, 1.0, 0.97), c(3, 1.06, 1.0)], DONE)
    assert r["verdict"] == ec.WAIT and r["minutes_to_low"] == 15


def test_flat_and_watching():
    quiet = [c(i, 1.01, 0.99) for i in range(16)]
    assert ec.judge(BUY, quiet, DONE)["verdict"] == ec.FLAT
    assert ec.judge(BUY, quiet[:3], T + timedelta(hours=1))["verdict"] == ec.WATCHING


class Bars:
    def __init__(self, b):
        self.b = b

    def bars(self, syms, tf, start, now):
        return {s: self.b for s in syms}


def test_update_and_summary(tmp_path):
    p = tmp_path / "e.csv"
    sells = {**BUY, "side": "sell"}
    assert ec.update(p, [BUY, sells], Bars([c(0, 1.03, 0.99)]), DONE) == 1
    s = ec.summarize(ec.read(p))
    assert s["judged"] == 1 and s["good_pct"] == 100.0
    assert ec.update(p, [BUY], Bars([]), DONE) == 0
