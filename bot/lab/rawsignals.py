"""Raw signal test (Brandon, 2026-12-09: "I don't want the rules we set to make us miss a winning strategy").

A strategy's 90-day result goes through the lab's account rules: 1-3 trades at once, bet size, whole contracts, the
cash floor, the daily pause and the 2-hour wait after a loss. When its slots are full it skips signals, and those are
never scored. This test scores every signal on its own, with no account rules:

  - every signal becomes its own trade, with the strategy's own stop and exits (trailing stop, target, breakeven,
    time limit) replayed on the 5-minute prices that followed;
  - one trade per coin at a time (a signal that repeats while the coin's raw trade is still open is the same setup);
  - market fills at the signal's price, with the coin's real costs (fees, slippage, funding) for "after costs",
    and none for "before costs".

What stays: the entry idea itself (incl. its trading hours, market mood and coin list), its stop and exits, and the
costs, because real money pays them. A strategy whose raw signals make money after costs, beat the random-entry
control's raw signals, also make money on the unseen last 30 days, but whose normal run lost, is a "hidden winner":
the rules, not the idea, are losing. The daily job then tries a version with more room (bot/lab/manage.py).
"""
import bisect
from datetime import timedelta

from bot.lab import venue
from bot.ledger import manage_position

MAX_HOLD = timedelta(days=14)      # a raw trade still open after this is closed at the last price
MIN_TRADES = 30                    # fewer raw trades: too few to call anything
HIDDEN_PF = 1.1
HIDDEN_CHECK_N = 10
BEAT_RANDOM = 0.2                  # % a trade better than the random control's raw signals


def simulate(sig, bars, times, p, step=timedelta(minutes=5)):
    """One signal as its own trade. sig: {"t", "sym", "side", "price", "stop", "atr"}; bars/times: the coin's candles
    and their start times (any range: only those starting at or after the signal are used). Returns
    {"t0", "t1", "gross", "net"} (fractions; net after costs) or None if the prices ran out before it closed."""
    t0, price, stop = sig["t"], sig["price"], sig["stop"]
    if not price or not stop:
        return None
    short = sig["side"] == "short"
    i = bisect.bisect_left(times, t0)
    if i >= len(bars):
        return None
    if short:                                   # long-view: upside-down prices, like the rest of the lab
        path = [{"t": b["t"], "o": 1 / b["o"], "h": 1 / b["l"], "l": 1 / b["h"], "c": 1 / b["c"]} for b in bars[i:]
                if b["o"] and b["h"] and b["l"] and b["c"]]
        entry, stp, atr_v = 1 / price, 1 / stop, (sig["atr"] / price ** 2) if sig.get("atr") else None
    else:
        path, entry, stp, atr_v = bars[i:], price, stop, sig.get("atr")
    if stp >= entry or not path:
        return None
    ts = times[i:i + len(path)]
    pos = {"entry": entry, "stop": stp, "first_stop": stp, "risk_pct": 1 - stp / entry, "high": entry,
           "trailing": False, "opened": t0.isoformat(), "last_bar": None, "mfe": 0.0, "mae": 0.0}
    limit = t0 + timedelta(hours=p["time_stop_hours"])
    k, now, px, t1 = 0, t0, None, None
    while k < len(path):
        end = limit if now < limit else now + timedelta(hours=1)     # one call to the time limit, then hourly
        j = max(bisect.bisect_right(ts, end - step, lo=k), k + 1)
        now = ts[j - 1] + step
        ex = manage_position(pos, path[k:j], atr_v, now, p)
        if ex:
            px, t1 = ex["price"], ts[bisect.bisect_left(ts, _parse(pos["last_bar"]), lo=k)] + step
            break
        k = j
        if now - t0 >= MAX_HOLD:
            px, t1 = path[j - 1]["c"], now
            break
    if px is None:
        return None
    g = px / entry - 1
    gross = g / (1 + g) if short else g                 # a short's real return from its upside-down gain
    pv = venue.params(p, sig["sym"], price)
    held = (t1 - t0).total_seconds() / 3600
    funding = held * p.get("funding_per_hour", 0.0) if (short or p.get("venue") == "cb_futures") else 0.0
    return {"t0": t0, "t1": t1, "gross": gross, "net": gross - 2 * (pv["fee"] + pv["slippage"]) - funding}


def _parse(ts):
    from bot.lab.engine import parse
    return parse(ts)


def run(signals, coins, p, step=timedelta(minutes=5)):
    """signals: every signal a strategy gave in the test (engine.step's raw list), in time order. coins: {symbol:
    backtest.Coin}. One trade per coin at a time. Returns the closed raw trades."""
    busy, out = {}, []
    for s in sorted(signals, key=lambda x: x["t"]):
        c = coins.get(s["sym"])
        if c is None or (s["sym"] in busy and s["t"] < busy[s["sym"]]):     # that coin's raw trade is still open
            continue
        r = simulate(s, c.b5, c.t5, p, step)
        if r is None:
            continue
        busy[s["sym"]] = r["t1"]
        out.append(r)
    return out


def _avg(xs):
    return round(sum(xs) / len(xs) * 100, 3) if xs else None


def summarize(rows, real_net, real_return_pct, cut):
    """rows: run() output. real_net: net returns (fractions) of the strategy's own closed trades in the same test.
    Returns the raw signal numbers in % a trade (learn = before cut, check = from cut on)."""
    if not rows:
        return {"trades": 0, "real_trades": len(real_net)}
    net = [r["net"] for r in rows]
    won, lost = sum(x for x in net if x > 0), -sum(x for x in net if x <= 0)
    check = [r["net"] for r in rows if r["t0"] >= cut]
    out = {"trades": len(rows), "real_trades": len(real_net),
           "taken_pct": round(min(len(real_net) / len(rows), 1.0) * 100, 1),
           "gross": _avg([r["gross"] for r in rows]), "net": _avg(net),
           "learn": _avg([r["net"] for r in rows if r["t0"] < cut]), "check": _avg(check), "check_n": len(check),
           "win_pct": round(sum(1 for x in net if x > 0) / len(net) * 100, 1),
           "pf": round(won / lost, 2) if lost > 0 else None, "real": _avg(real_net), "real_return_pct": real_return_pct}
    out["wins_raw"] = bool(len(rows) >= MIN_TRADES and out["net"] > 0 and (out["pf"] is None or out["pf"] >= HIDDEN_PF)
                           and len(check) >= HIDDEN_CHECK_N and (out["check"] or 0) > 0)
    return out


def mark(results, control="Y"):
    """After every strategy is summarized: compare with the random control's raw signals and flag hidden winners
    (raw signals win and beat random, but the normal run lost money). Changes results in place."""
    base = next((r.get("raw", {}).get("net") for r in results if r["id"] == control), None)
    for r in results:
        x = r.get("raw")
        if not x or not x.get("trades"):
            continue
        x["random_net"] = base
        x["beats_random"] = base is not None and x["net"] is not None and x["net"] >= base + BEAT_RANDOM
        x["hidden"] = bool(x.get("wins_raw") and x["beats_random"] and r["id"] not in ("Y", "Z")
                           and (r.get("return_pct") or 0) <= 0)


def section(results, top=25):
    """The README table."""
    rows = [r for r in results if (r.get("raw") or {}).get("trades")]
    if not rows:
        return []
    base = next((r["raw"].get("random_net") for r in rows if r["raw"].get("random_net") is not None), None)
    rows.sort(key=lambda r: -(r["raw"]["net"] if r["raw"]["net"] is not None else -1e9))
    keep = rows[:top] + [r for r in rows[top:] if r["id"] in ("A", "Y", "Z")]
    f = lambda v, s="%": "—" if v is None else f"{v:+.2f}{s}"
    out = ["## Every signal, no account rules (raw signal test)", "",
           "Each strategy's signals scored on their own, with no limit on trades at once, no bet size or whole contracts, "
           "no cash floor, daily pause or wait after a loss: every signal is its own trade with the strategy's own stop and "
           "exits, one trade per coin at a time, at the coin's real costs. Taken = how many of these its normal run "
           "actually traded. Learn / check = first 60 / last 30 days. "
           + (f"Random signals (Y) make {base:+.2f}% a trade: an idea needs clearly more. " if base is not None else "")
           + "**Hidden winner** = its raw signals make money after costs, beat random by 0.2%+ a trade and also win on the "
           "last 30 days, but its normal run lost: the rules, not the idea, are losing, so the daily job tries a version "
           "with more room.", "",
           "| Strategy | Raw trades | Taken | Before costs | After costs | Learn / check | Win rate | Profit factor | Its own trades | Its return | Verdict |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in keep:
        x = r["raw"]
        verdict = ("**hidden winner**" if x.get("hidden") else "wins raw and in its run" if x.get("wins_raw") and x.get("beats_random")
                   else "no better than random" if not x.get("beats_random") else "beats random, not enough to win")
        out.append(f"| {r['id']}. {r['name'][:60]} | {x['trades']} | {x['taken_pct']}% | {f(x['gross'])} | {f(x['net'])} | "
                   f"{f(x['learn'])} / {f(x['check'])} | {x['win_pct']}% | {x['pf'] if x['pf'] is not None else '—'} | "
                   f"{f(x['real'])} | {r.get('return_pct', 0):+.1f}% | {verdict} |")
    return out + [""]
