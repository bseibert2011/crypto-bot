import json
from datetime import datetime, timedelta, timezone

import pytest

from bot import smartmoney as sm
from bot.lab import signals, smart

NOW = datetime(2026, 12, 8, 2, 0, tzinfo=timezone.utc)
MS = lambda dt: int(dt.timestamp() * 1000)


def lb_row(addr, account, month_pnl, month_roi, all_pnl, vlm, week=1.0, name=None):
    w = lambda pnl, roi, v: {"pnl": str(pnl), "roi": str(roi), "vlm": str(v)}
    return {"ethAddress": addr, "accountValue": str(account), "displayName": name,
            "windowPerformances": [["day", w(0, 0, 0)], ["week", w(week, 0.01, vlm / 4)],
                                   ["month", w(month_pnl, month_roi, vlm)], ["allTime", w(all_pnl, 1, vlm * 10)]]}


LB = {"leaderboardRows": [
    lb_row("0xgood1", 2_000_000, 300_000, 0.15, 5_000_000, 40_000_000, name="steady"),
    lb_row("0xgood2", 500_000, 100_000, 0.20, 400_000, 5_000_000),
    lb_row("0xsmall", 20_000, 9_000, 0.45, 30_000, 2_000_000),            # too small
    lb_row("0xbot", 1_000_000, 50_000, 0.05, 900_000, 900_000_000),       # volume 900x account: market maker
    lb_row("0xlotto", 300_000, 900_000, 9.0, 950_000, 3_000_000),         # +900% month: lottery ticket
    lb_row("0xloser", 3_000_000, 200_000, 0.07, -1_000_000, 30_000_000),  # loses all-time
    lb_row("0xcold", 3_000_000, 200_000, 0.07, 1_000_000, 30_000_000, week=-5000),   # losing this week
]}


def fill(minutes, coin, d, px, sz, tid):
    return {"coin": coin, "px": str(px), "sz": str(sz), "side": "B" if "Long" in d.split(">")[-1] else "A",
            "time": MS(NOW + timedelta(minutes=minutes)), "dir": d, "closedPnl": "0", "hash": f"0x{tid}", "tid": tid}


class Resp:
    def __init__(self, code, j):
        self.status_code, self._j = code, j

    def json(self):
        return self._j


class FakeHL:
    def __init__(self, fills_by_user):
        self.fills, self.posts, self.headers = fills_by_user, [], {}

    def get(self, url, timeout=None):
        assert url == sm.LEADERBOARD_URL
        return Resp(200, LB)

    def post(self, url, json=None, timeout=None):
        assert url == sm.INFO_URL and json["type"] == "userFillsByTime"
        self.posts.append(json)
        f = [x for x in self.fills.get(json["user"], []) if json["startTime"] <= x["time"] <= json["endTime"]]
        return Resp(200, sorted(f, key=lambda x: x["time"])[:500])         # pages of 500 like the docs warn


def hl(fills=None):
    return sm.Hyperliquid(session=FakeHL(fills or {}), pace=0)


def test_symbols_map_including_thousand_unit_coins():
    assert sm.symbol_for("BTC") == "BTC/USD" and sm.symbol_for("kPEPE") == "PEPE/USD" and sm.symbol_for("kBONK") == "BONK/USD"
    assert sm.symbol_for("@107") is None and sm.symbol_for("xyz:XYZ100") is None and sm.symbol_for("RNDR") == "RENDER/USD"


def test_only_consistent_winners_are_tracked():
    picked = sm.pick(hl().leaderboard())
    assert [p["address"] for p in picked] == ["0xgood1", "0xgood2"]


def test_fills_page_through_more_than_one_response():
    many = [fill(i, "ETH", "Open Long", 3000, 1, i) for i in range(1, 1300)]
    got = hl({"0xa": many}).fills("0xa", NOW, NOW + timedelta(days=1))
    assert len(got) == 1299 and [f["tid"] for f in got] == sorted(f["tid"] for f in got)


def test_events_group_fills_and_classify_direction():
    f = [fill(1, "kPEPE", "Open Long", 0.01, 1e6, 1), fill(2, "kPEPE", "Open Long", 0.011, 1e6, 2),   # one buy
         fill(20, "kPEPE", "Close Long", 0.012, 2e6, 3), fill(30, "SOL", "Long > Short", 150, 100, 4),
         fill(31, "@107", "Buy", 1, 1, 5), fill(40, "ETH", "Liquidated Isolated Long", 1, 1, 6)]
    ev = sm.events(f, "0xa")
    assert [(e["symbol"], e["action"]) for e in ev] == [("PEPE/USD", "buy"), ("PEPE/USD", "close long"), ("SOL/USD", "sell")]
    assert ev[0]["usd"] == pytest.approx(21000) and ev[0]["fills"] == 2 and ev[0]["px"] == pytest.approx(0.010524, rel=1e-3)


def test_collector_sweeps_new_trades_once(tmp_path):
    tp = tmp_path / "traders.json"
    tp.write_text(json.dumps({"traders": [{"address": "0xa"}]}))
    data = {"0xa": [fill(-30, "BTC", "Open Long", 60000, 1, 1)]}
    c = sm.Collector(tmp_path, tp, client=hl(data), log=lambda m: None)
    assert len(c.sweep(NOW)) == 1
    assert c.sweep(NOW + timedelta(minutes=3)) == []                         # nothing new: nothing added twice
    data["0xa"].append(fill(2, "DOGE", "Open Short", 0.2, 1e5, 2))
    got = c.sweep(NOW + timedelta(minutes=6))
    assert [(e["symbol"], e["action"]) for e in got] == [("DOGE/USD", "sell")]
    again = sm.Collector(tmp_path, tp, client=hl(data), log=lambda m: None)   # survives a restart
    assert len(again.snapshot()) == 2


def test_follow_signal_needs_enough_traders_money_and_net_buying():
    ev = lambda m, who, act, usd: {"ts": (NOW - timedelta(minutes=m)).isoformat(), "trader": who, "symbol": "SOL/USD", "action": act, "usd": usd}
    p1 = {"sm_traders": 1, "sm_window": 60, "sm_usd": 25000}
    assert signals.smart_money({"smart": [ev(10, "a", "buy", 50000)], "now": NOW}, p1) is not None
    assert signals.smart_money({"smart": [ev(90, "a", "buy", 50000)], "now": NOW}, p1) is None             # too old
    assert signals.smart_money({"smart": [ev(10, "a", "buy", 5000)], "now": NOW}, p1) is None              # too small
    assert signals.smart_money({"smart": [ev(10, "a", "buy", 50000), ev(5, "b", "sell", 90000)], "now": NOW}, p1) is None
    p2 = {**p1, "sm_traders": 2}
    assert signals.smart_money({"smart": [ev(10, "a", "buy", 50000)], "now": NOW}, p2) is None
    assert signals.smart_money({"smart": [ev(10, "a", "buy", 50000), ev(20, "b", "buy", 30000)], "now": NOW}, p2) is not None
    assert signals.smart_money({"smart": [ev(-5, "a", "buy", 50000)], "now": NOW}, p1) is None             # future: never


def test_study_measures_price_after_their_trades(tmp_path):
    t0 = NOW - timedelta(days=3)
    b5 = [{"t": (t0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "c": 100 * (1.0001 ** i)} for i in range(864)]
    ev = [{"ts": (t0 + timedelta(hours=10)).isoformat(), "symbol": "SOL/USD", "action": "buy", "usd": 300000},
          {"ts": (t0 + timedelta(hours=20)).isoformat(), "symbol": "SOL/USD", "action": "sell", "usd": 1000}]
    res = smart.study(ev, {"SOL/USD": b5})
    assert res["after_their_buys"]["1h"]["n"] == 1 and res["after_their_buys"]["1h"]["avg_pct"] == pytest.approx(0.12, abs=0.01)
    assert res["after_big_buys"]["24h"]["n"] == 1 and res["normal"]["1h"]["n"] > 10


def test_daily_run_writes_the_list_and_report(tmp_path):
    t0 = NOW - timedelta(days=2)
    b5 = {"BTC/USD": [{"t": (t0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": 60000, "h": 60010, "l": 59990, "c": 60000}
                      for i in range(600)]}
    data = {"0xgood1": [fill(-600, "BTC", "Open Long", 60000, 2, 1)]}
    res = smart.run(tmp_path, b5, hl=hl(data), now=NOW, log=lambda m: None)
    tr = json.loads((tmp_path / "smart" / "traders.json").read_text())
    assert [t["address"] for t in tr["traders"]] == ["0xgood1", "0xgood2"] and res["events"] == 1
    assert "Read with care" in (tmp_path / "smart" / "README.md").read_text()


def test_live_lab_feeds_trader_events_to_strategies(tmp_path, monkeypatch):
    from bot.lab import live
    from tests.test_lab import FakeAlpaca, minute_walk, T0
    sp = tmp_path / "s.json"
    sp.write_text(json.dumps({"strategies": [{"id": "SMX", "name": "follow", "family": "smart_money", "check_every": 1,
                                              "set": {"sm_traders": 1, "sm_usd": 10000, "sm_window": 30}, "status": "active"}]}))
    monkeypatch.setattr(live, "universe", lambda: ["BTC/USD", "DOGE/USD"])
    n = 60 * 24 * 3
    data = FakeAlpaca({"BTC/USD": minute_walk(n, 1, 60000), "DOGE/USD": minute_walk(n, 2)})
    lab = live.Lab(tmp_path / "live", sp)

    class Snap:
        def snapshot(self):
            return [{"ts": (T0 + timedelta(minutes=n - 70)).isoformat(), "trader": "0xa", "symbol": "DOGE/USD", "action": "buy", "usd": 80000}]
    lab.smart = Snap()
    bought = []
    for i in range(n - 75, n - 60):
        now = T0 + timedelta(minutes=i)
        data.clock = now
        bought += [t for t in lab.minute(data, now, {})[0] if t["side"] == "buy"]
    assert [t["symbol"] for t in bought] == ["DOGE/USD"]


def test_timing_holds_and_versus_us():
    t0 = NOW - timedelta(days=2)
    b5 = {"SOL/USD": [{"t": (t0 + timedelta(minutes=5 * i)).strftime("%Y-%m-%dT%H:%M:%SZ"), "o": 100 + i * 0.02,
                       "h": 100 + i * 0.02 + 0.05, "l": 100 + i * 0.02 - 0.05, "c": 100 + i * 0.02} for i in range(576)]}
    buy_t, out_t = t0 + timedelta(hours=10), t0 + timedelta(hours=14)
    ev = [{"ts": buy_t.isoformat(), "trader": "a", "symbol": "SOL/USD", "action": "buy", "usd": 1e5, "px": 102.4},
          {"ts": out_t.isoformat(), "trader": "a", "symbol": "SOL/USD", "action": "close long", "usd": 1e5, "px": 103.4}]
    tm = smart.timing(ev, b5, NOW)
    assert tm["their_buys"]["judged"] == 1 and tm["their_exits"]["judged"] == 1
    assert tm["their_exits"]["too_early_pct"] == 100.0                     # the price kept climbing after they left
    h = smart.holds(ev)
    assert h == {"trades": 1, "median_hours": 4.0, "median_move_pct": pytest.approx(0.98, abs=0.01), "won_share": 100.0}
    ours = [{"ts": (buy_t + timedelta(minutes=45)).isoformat(), "symbol": "SOL/USD", "side": "buy", "price": "103"},
            {"ts": (out_t + timedelta(minutes=30)).isoformat(), "symbol": "SOL/USD", "side": "sell", "price": "104"},
            {"ts": (buy_t - timedelta(hours=1)).isoformat(), "symbol": "SOL/USD", "side": "buy", "price": "102"}]
    v = smart.versus_us(ev, ours)
    assert v["our_buys"] == 2 and v["they_bought_first"] == 1 and v["median_minutes_ahead_on_buys"] == 45.0
    assert v["we_paid_more_pct_median"] == pytest.approx(0.59, abs=0.02) and v["they_sold_first"] == 1


def test_only_our_coins_are_kept_when_asked():
    f = [fill(1, "ENA", "Open Long", 0.1, 1e6, 1), fill(2, "BTC", "Open Long", 60000, 1, 2)]
    assert [e["symbol"] for e in sm.events(f, "0xa", coins={"BTC/USD"})] == ["BTC/USD"]
    assert len(sm.events(f, "0xa")) == 2
