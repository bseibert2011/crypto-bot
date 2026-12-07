import json
import shutil
from datetime import timedelta
from pathlib import Path

from bot import run
from tests.test_core import P, T0, bar, flat, hourly_up


class FakeData:
    calls = 0

    def __init__(self, b15):
        self.b15 = b15

    def discover_universe(self):
        return ["BTC/USD", "DOGE/USD"]

    def bars(self, symbols, tf, start, now):
        if tf == "1Hour":
            return {s: hourly_up() for s in symbols}
        return {s: self.b15.get(s, flat(40)) for s in symbols}

    def latest_quotes(self, symbols):
        return {s: {"ap": 1.05, "bp": 1.04} for s in symbols}


def setup(tmp_path, monkeypatch):
    (tmp_path / "config").mkdir()
    shutil.copy(Path(run.__file__).parent.parent / "config" / "params.json", tmp_path / "config")
    monkeypatch.setattr(run, "ROOT", tmp_path)


def test_cycle_buys_breakout_then_stops_out(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    doge = flat(39) + [bar(39, 1.0, 1.06, 1.0, 1.05, v=400)]
    now = T0 + timedelta(minutes=15 * 40)
    s, L = run.cycle(now, FakeData({"DOGE/USD": doge}), P)
    assert s["trades"] == 1 and "DOGE/USD" in L.positions
    assert L.cash == 300.0                      # 40% of $500
    assert (tmp_path / "README.md").read_text().count("DOGE/USD") >= 1

    stop = L.positions["DOGE/USD"]["stop"]
    doge2 = doge + [bar(40, 1.04, 1.04, stop * 0.99, stop * 0.99)]
    s, L = run.cycle(now + timedelta(minutes=15), FakeData({"DOGE/USD": doge2}), P)
    assert "DOGE/USD" not in L.positions
    rows = (tmp_path / "data" / "trades.csv").read_text().splitlines()
    assert len(rows) == 3 and ",stop," in rows[2]
    assert L.vault == 0.0
    state = json.loads((tmp_path / "state" / "ledger.json").read_text())
    assert state["cooldown"]["DOGE/USD"]


def test_risk_off_blocks_entries(tmp_path, monkeypatch):
    setup(tmp_path, monkeypatch)
    now = T0 + timedelta(minutes=15 * 40)
    (tmp_path / "config" / "market_view.json").write_text(json.dumps(
        {"date": now.date().isoformat(), "mode": "risk_off", "note": "test"}))
    doge = flat(39) + [bar(39, 1.0, 1.06, 1.0, 1.05, v=400)]
    s, L = run.cycle(now, FakeData({"DOGE/USD": doge}), P)
    assert s["trades"] == 0
