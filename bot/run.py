"""One 15-minute cycle: manage open trades, look for new ones, update the books and the scoreboard."""
import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from bot import afterexit, entrycheck
from bot.data import market_data
from bot.indicators import atr
from bot.ledger import Ledger, manage_position
from bot.scoreboard import write_scoreboard
from bot.strategy import entry_signal, initial_stop

ROOT = Path(__file__).resolve().parent.parent


def _json(path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def _append_csv(path, rows):
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = []
    if path.exists():
        with path.open() as f:
            fields = next(csv.reader(f), [])
    for r in rows:
        for k in r:
            if k not in fields:
                fields.append(k)
    existing = []
    if path.exists():
        with path.open() as f:
            existing = list(csv.DictReader(f))
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, restval="")
        w.writeheader()
        w.writerows(existing + rows)


def market_view(now):
    v = _json(ROOT / "config" / "market_view.json", {})
    try:
        if now.date() - datetime.fromisoformat(v["date"]).date() > timedelta(days=2):
            return {}
    except (KeyError, ValueError, TypeError):
        return {}
    return v


def cycle(now, data, p):
    state_dir = ROOT / "state"
    ledger = Ledger(_json(state_dir / "ledger.json", None)) if (state_dir / "ledger.json").exists() else Ledger.fresh(p)
    uni = _json(state_dir / "universe.json", {})
    if not uni.get("symbols") or now - datetime.fromisoformat(uni["updated"]) > timedelta(days=7):
        syms = data.discover_universe()
        if syms:
            uni = {"updated": now.isoformat(), "symbols": syms}
    symbols = sorted(set(uni.get("symbols", [])) | set(ledger.positions))
    if not symbols:
        return {"error": "no coins found to trade"}, ledger

    b15 = data.bars(symbols, "15Min", now - timedelta(days=2), now)
    b1h = data.bars(symbols, "1Hour", now - timedelta(days=4), now)
    quotes = data.latest_quotes(symbols)
    prices = {s: (q["ap"] + q["bp"]) / 2 for s, q in quotes.items() if q.get("ap") and q.get("bp")}
    trades = []

    # 1) manage open trades
    for sym in list(ledger.positions):
        bars = b15.get(sym) or []
        if not bars:
            continue
        ex = manage_position(ledger.positions[sym], bars, atr(bars, p["atr_period"]), now, p)
        if ex:
            price = ex["price"]
            if ex["reason"] == "time" and quotes.get(sym, {}).get("bp"):
                price = quotes[sym]["bp"]
            trades.append(ledger.sell(sym, price, ex["reason"], now, p))

    # 2) new trades
    view = market_view(now)
    btc = b15.get("BTC/USD") or []
    btc_4h = btc[-1]["c"] / btc[-17]["c"] - 1 if len(btc) >= 17 else None
    signals = []
    if view.get("mode") != "risk_off":
        for sym in symbols:
            if sym in ledger.positions or sym in view.get("avoid", []) or ledger.in_cooldown(sym, now):
                continue
            sig = entry_signal(b15.get(sym) or [], b1h.get(sym) or [], btc_4h, p)
            if sig and quotes.get(sym, {}).get("ap"):
                sig["score"] = sig["vol_ratio"] * (1.5 if sym in view.get("favor", []) else 1.0)
                signals.append((sym, sig))
    for sym, sig in sorted(signals, key=lambda x: -x[1]["score"]):
        if not ledger.can_open(prices, now, p):
            break
        dollars = min(p["position_pct"] * ledger.tradable(prices), ledger.cash)
        if dollars < 10:
            break
        ask = quotes[sym]["ap"]
        stop = initial_stop(ask * (1 + p["slippage"]), sig["atr"], p)
        trades.append(ledger.buy(sym, ask, dollars, stop, now, p,
                                 info={"vol_ratio": sig["vol_ratio"], "btc_4h": round(btc_4h or 0, 4)}))
        ledger.positions[sym]["last_bar"] = sig["bar"]
    ledger.can_open(prices, now, p)     # keeps the day's starting balance current

    # 3) books
    eq = {"ts": now.isoformat(), "equity": round(ledger.equity(prices), 4),
          "tradable": round(ledger.tradable(prices), 4), "vault": round(ledger.vault, 4),
          "cash": round(ledger.cash, 4), "positions": len(ledger.positions)}
    _append_csv(ROOT / "data" / "trades.csv", trades)
    _append_csv(ROOT / "data" / "equity.csv", [eq])
    state_dir.mkdir(exist_ok=True)
    (state_dir / "ledger.json").write_text(json.dumps(ledger.to_dict(), indent=1))
    (state_dir / "universe.json").write_text(json.dumps(uni, indent=1))
    try:                                 # watch each sale for 24h to learn if it was a good exit; never blocks trading
        with (ROOT / "data" / "trades.csv").open() as f:
            rows = list(csv.DictReader(f))
        afterexit.update(ROOT / "data" / "after_exit.csv", rows, data, now)
        entrycheck.update(ROOT / "data" / "entry_check.csv", rows, data, now)
    except Exception as e:               # noqa: BLE001
        print(f"after-exit check skipped: {e}", file=sys.stderr)
    write_scoreboard(ROOT, ledger, prices, p, now, view)
    return {"symbols": len(symbols), "with_15m_bars": sum(1 for v in b15.values() if len(v) >= 22),
            "with_1h_bars": sum(1 for v in b1h.values() if len(v) >= p["trend_ema_1h"]),
            "quotes": len(quotes), "btc_4h": btc_4h, "signals": len(signals), "trades": len(trades), **eq,
            "data_calls": data.calls}, ledger


LIVE_GRACE_MIN = 40     # the server runner checks in every 15 min; after 40 quiet min GitHub takes over


def live_runner_active(now):
    hb = _json(ROOT / "state" / "live.json", {})
    try:
        return now - datetime.fromisoformat(hb["last_cycle"]) < timedelta(minutes=LIVE_GRACE_MIN)
    except (KeyError, ValueError, TypeError):
        return False


def main():
    now = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    if live_runner_active(now):
        print("server runner is live; GitHub run standing aside")
        return 0
    p = json.loads((ROOT / "config" / "params.json").read_text())
    summary, _ = cycle(now, market_data(), p)
    print(json.dumps(summary, indent=1))
    return 1 if "error" in summary else 0


if __name__ == "__main__":
    sys.exit(main())
