import json
from datetime import timedelta

from bot import live, run
from tests.test_core import P, T0, bar, flat
from tests.test_cycle import FakeData, setup


class Quotes(FakeData):
    def __init__(self, bid, ask):
        super().__init__({})
        self.q = {"ap": ask, "bp": bid}
        self.asked = []

    def latest_quotes(self, symbols):
        self.asked.append(list(symbols))
        return {s: dict(self.q) for s in symbols}


def open_doge(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    doge = flat(39) + [bar(39, 1.0, 1.06, 1.0, 1.05, v=400)]
    now = T0 + timedelta(minutes=15 * 40)
    _, L = run.cycle(now, FakeData({"DOGE/USD": doge}), P)
    return now, L.positions["DOGE/USD"]["stop"]


def test_stop_check_sells_at_bid_when_price_reaches_stop(tmp_path, monkeypatch):
    now, stop = open_doge(tmp_path, monkeypatch)
    trades = live.check_stops(now + timedelta(minutes=3), Quotes(stop * 0.99, stop * 1.0), P)
    assert len(trades) == 1 and trades[0]["reason"] == "stop"
    assert trades[0]["price"] < stop                       # filled at the bid, minus slippage
    state = json.loads((tmp_path / "state" / "ledger.json").read_text())
    assert state["positions"] == {} and state["cooldown"]["DOGE/USD"]
    rows = (tmp_path / "data" / "trades.csv").read_text().splitlines()
    assert len(rows) == 3 and ",sell," in rows[2]


def test_stop_check_holds_above_stop(tmp_path, monkeypatch):
    now, stop = open_doge(tmp_path, monkeypatch)
    before = (tmp_path / "state" / "ledger.json").read_text()
    assert live.check_stops(now + timedelta(minutes=3), Quotes(stop * 1.02, stop * 1.03), P) == []
    assert (tmp_path / "state" / "ledger.json").read_text() == before


def test_stop_check_does_nothing_without_positions(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    q = Quotes(1.0, 1.0)
    assert live.check_stops(T0, q, P) == [] and q.asked == []


def test_cycle_times_follow_bar_closes():
    t = T0 + timedelta(minutes=7, seconds=5)
    assert live.next_cycle_time(t) == T0 + timedelta(minutes=15, seconds=live.CYCLE_DELAY_S)
    t = T0 + timedelta(seconds=10)
    assert live.next_cycle_time(t) == T0 + timedelta(seconds=live.CYCLE_DELAY_S)


def test_github_run_stands_aside_while_server_is_live(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    (tmp_path / "state").mkdir()
    (tmp_path / "state" / "live.json").write_text(json.dumps({"last_cycle": T0.isoformat()}))
    assert run.live_runner_active(T0 + timedelta(minutes=20))
    assert not run.live_runner_active(T0 + timedelta(minutes=run.LIVE_GRACE_MIN + 1))


def test_github_run_proceeds_without_heartbeat(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    assert not run.live_runner_active(T0)


def test_stops_are_checked_every_few_seconds():
    assert live.STOP_CHECK_S <= 5


def test_save_copies_lab_results(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    (tmp_path / "lab" / "live").mkdir(parents=True)
    (tmp_path / "lab" / "live" / "summary.json").write_text('{"results": []}')
    live.copy_lab_results()
    assert (tmp_path / "lab" / "live-summary.json").read_text() == '{"results": []}'
    assert not (tmp_path / "lab" / "live-trades.csv").exists()


def test_books_save_even_without_lab_folder(tmp_path, monkeypatch):
    import subprocess
    setup(tmp_path, monkeypatch)
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "config", "user.email", "t@t"], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "config", "user.name", "t"], check=True)
    for d in ("data", "state"):
        (tmp_path / d).mkdir()
    (tmp_path / "data" / "trades.csv").write_text("x\n")
    (tmp_path / "README.md").write_text("x\n")
    monkeypatch.setattr(live.time, "sleep", lambda s: None)
    live.save("test")                        # push fails (no remote) but the commit must happen
    log = subprocess.run(["git", "-C", str(tmp_path), "log", "--stat", "--format=%s"], capture_output=True, text=True).stdout
    assert "data/trades.csv" in log


def test_watcher_notices_new_code(tmp_path):
    import os
    from bot.selfupdate import Watcher
    f = tmp_path / "a.py"
    f.write_text("x = 1\n")
    w = Watcher(tmp_path)
    assert not w.changed()
    f.write_text("x = 22\n")
    os.utime(f, ns=(1, 1))
    assert w.changed()


def test_restart_waits_for_next_scheduled_cycle(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    assert live.first_cycle_time(T0) == T0                                    # no heartbeat: cycle now
    (tmp_path / "state").mkdir()
    (tmp_path / "state" / "live.json").write_text(json.dumps({"last_cycle": T0.isoformat()}))
    t = T0 + timedelta(minutes=1)
    assert live.first_cycle_time(t) == T0 + timedelta(minutes=15, seconds=live.CYCLE_DELAY_S)
    late = T0 + timedelta(minutes=40)
    assert live.first_cycle_time(late) == late                                # long gap: catch up straight away
