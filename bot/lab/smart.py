"""Daily part of the top-trader tracking (run by the lab job on GitHub): refresh who we track, collect their last
90 days of trades on our coins, and study whether the price kept going their way on Coinbase.

Writes lab/smart/traders.json (who the server's collector follows), lab/smart/events.csv, lab/smart/results.json
and lab/smart/README.md.

Read the study with care: the traders are chosen because their recent results are good, so their recent trades
are bound to look good ("survivorship"). It is a rough guide only; the live lab's smart_money strategies are the
real test.
"""
import bisect
import json
from datetime import datetime, timedelta, timezone

from bot import smartmoney as sm

COST = 0.7               # % per buy-and-sell with market orders
LAG_MIN = 2              # we can't copy instantly: price taken a couple of minutes after their trade
HORIZONS = {"1h": 12, "4h": 48, "24h": 288}      # in 5-minute candles


def _closes(b5):
    t = [datetime.fromisoformat(b["t"].replace("Z", "+00:00")) for b in b5]
    return t, [b["c"] for b in b5]


def forward(t, c, when):
    """Price change (%) from the first 5-minute close after `when` to 1h/4h/24h later, or None past the data."""
    i = bisect.bisect_left(t, when - timedelta(minutes=5))     # candle that closes at or after `when`
    while i < len(t) and t[i] + timedelta(minutes=5) < when:
        i += 1
    out = {}
    for k, n in HORIZONS.items():
        out[k] = round((c[i + n] / c[i] - 1) * 100, 3) if i + n < len(c) and c[i] else None
    return out


def summarize(rets):
    out = {}
    for k in HORIZONS:
        v = [r[k] for r in rets if r.get(k) is not None]
        out[k] = {"n": len(v), "avg_pct": round(sum(v) / len(v), 3) if v else None,
                  "up_share": round(sum(1 for x in v if x > 0) / len(v) * 100, 1) if v else None,
                  "beat_costs_share": round(sum(1 for x in v if x > COST) / len(v) * 100, 1) if v else None}
    return out


def study(events, bars5):
    series = {s: _closes(b) for s, b in bars5.items() if b}
    by = {"buy": [], "sell": []}
    for e in events:
        if e["action"] in by and e["symbol"] in series:
            t, c = series[e["symbol"]]
            by[e["action"]].append(forward(t, c, datetime.fromisoformat(e["ts"]) + timedelta(minutes=LAG_MIN)))
    base = []                                                   # normal: every 4 hours on every coin
    for s, (t, c) in series.items():
        for i in range(0, len(t), 48):
            base.append(forward(t, c, t[i] + timedelta(minutes=5)))
    big = [e for e in events if e["action"] == "buy" and e["usd"] >= 250_000 and e["symbol"] in series]
    big_r = [forward(*series[e["symbol"]], datetime.fromisoformat(e["ts"]) + timedelta(minutes=LAG_MIN)) for e in big]
    return {"after_their_buys": summarize(by["buy"]), "after_their_sells": summarize(by["sell"]),
            "after_big_buys": summarize(big_r), "normal": summarize(base), "cost_pct": COST, "lag_min": LAG_MIN}


def run(lab_dir, bars5, hl=None, days=90, now=None, log=print):
    hl = hl or sm.Hyperliquid()
    now = now or datetime.now(timezone.utc)
    folder = lab_dir / "smart"
    folder.mkdir(parents=True, exist_ok=True)
    rows = hl.leaderboard()
    picked = sm.pick(rows)
    if not picked:
        log("top traders: leaderboard empty or nobody passed the filters; keeping the old list")
        return None
    keep = ("address", "name", "account", "pnl_month", "roi_month", "pnl_allTime", "vlm_month", "pnl_week")
    (folder / "traders.json").write_text(json.dumps({
        "updated": now.isoformat(), "leaderboard_size": len(rows),
        "rules": {"min_account": sm.MIN_ACCOUNT, "min_month_volume": sm.MIN_MONTH_VLM, "max_turnover": sm.MAX_TURNOVER,
                  "month_roi": sm.ROI_RANGE, "profitable": "this week, this month and all-time"},
        "traders": [{k: r[k] for k in keep} for r in picked]}, indent=1))
    events, coins = [], sm.our_coins()
    for r in picked:
        try:
            events += sm.events(hl.fills(r["address"], now - timedelta(days=days), now), r["address"], coins=coins)
        except Exception as e:                                  # noqa: BLE001
            log(f"top traders: fills for {r['address'][:8]} failed: {e}")
    events.sort(key=lambda e: e["ts"])
    sm.write_events(folder / "events.csv", events)
    res = study(events, bars5)
    res["timing"] = timing(events, bars5, now)
    res["holds"] = holds(events)
    ours = []
    for path, tag in ((lab_dir.parent / "data" / "trades.csv", "contest"), (lab_dir / "live-trades.csv", "lab")):
        try:
            import csv
            with path.open() as f:
                ours += [{**r, "who": tag} for r in csv.DictReader(f)]
        except OSError:
            pass
    res["vs_contest_bot"] = versus_us(events, [r for r in ours if r["who"] == "contest"])
    res["vs_lab"] = versus_us(events, [r for r in ours if r["who"] == "lab"])
    res.update({"updated": now.isoformat(), "traders": len(picked), "events": len(events),
                "events_on_our_coins_by_action": {a: sum(1 for e in events if e["action"] == a)
                                                  for a in ("buy", "sell", "close long", "close short")}})
    (folder / "results.json").write_text(json.dumps(res, indent=1))
    write_readme(res, picked, folder)
    log(f"top traders: tracking {len(picked)}, {len(events)} trades on our coins in {days} days")
    return res


def write_readme(res, picked, folder):
    def row(name, s):
        cells = [f"{s[k]['avg_pct']:+.2f}% ({s[k]['up_share']}% up)" if s[k]["avg_pct"] is not None else "—" for k in HORIZONS]
        return f"| {name} | {s['1h']['n']} | " + " | ".join(cells) + " |"
    lines = ["# Top traders (Hyperliquid)", "",
             f"Tracking {res['traders']} consistent winners from Hyperliquid's public leaderboard (profitable this week, "
             f"this month and all-time; $100k+ accounts; no market-making bots). {res['events']:,} of their trades on our "
             "coins in the last 90 days.", "",
             f"What the price did on Coinbase after their trades, starting {res['lag_min']} minutes later (we can't copy "
             f"instantly). A copy only pays if the move beats about {res['cost_pct']}% in costs.", "",
             "| After... | Times | 1 hour | 4 hours | 24 hours |", "|---|---|---|---|---|",
             row("they bought (opened a long)", res["after_their_buys"]),
             row("they bought $250k or more", res["after_big_buys"]),
             row("they sold (opened a short)", res["after_their_sells"]),
             row("any moment (normal)", res["normal"]), "",
             "## How they time it", "",
             _timing_lines(res), "",
             "**Read with care:** these traders were picked *because* they did well recently, so their recent trades "
             "are bound to look good. This is a rough guide; the live lab's follow-the-top-traders strategies (SM1-SM4) "
             "are the real test, going forward.", "",
             "## Who we track", "", "| Trader | Account | This month | All-time |", "|---|---|---|---|"]
    for r in picked:
        nm = r.get("name") or (r["address"][:6] + "…" + r["address"][-4:])
        lines.append(f"| {nm} | ${r['account']:,.0f} | {r['roi_month'] * 100:+.1f}% (${r['pnl_month']:,.0f}) | ${r['pnl_allTime']:,.0f} |")
    (folder / "README.md").write_text("\n".join(lines) + "\n")


# ---------- learning from their timing (Brandon, 2026-12-08: not to copy them, but to learn when to get in and out)
def _bars_by_coin(bars5):
    out = {}
    for s, b in bars5.items():
        out[s] = ([datetime.fromisoformat(x["t"].replace("Z", "+00:00")) for x in b], b)
    return out


def _window(series, start, end):
    t, b = series
    return b[bisect.bisect_left(t, start):bisect.bisect_left(t, end)]


def timing(events, bars5, now):
    """Judge their buys and sells with the same checks our own trades get (bot/entrycheck.py, bot/afterexit.py).
    Their stops aren't public, so one risk unit is taken as 5%."""
    from bot import afterexit, entrycheck
    series = _bars_by_coin(bars5)
    buys, exits = [], []
    for e in events:
        if e["symbol"] not in series or not e.get("px"):
            continue
        t0 = datetime.fromisoformat(e["ts"])
        row = {"ts": e["ts"], "symbol": e["symbol"], "price": e["px"], "stop": e["px"] * 0.95,
               "entry": e["px"], "first_stop": e["px"] * 0.95}
        if e["action"] == "buy":
            buys.append(entrycheck.judge(row, _window(series[e["symbol"]], t0 - entrycheck.BEFORE, t0 + entrycheck.AFTER), now))
        elif e["action"] == "close long":
            exits.append(afterexit.judge(row, _window(series[e["symbol"]], t0, t0 + afterexit.WINDOW), now))
    return {"their_buys": entrycheck.summarize(buys), "their_exits": afterexit.summarize(exits)}


def holds(events):
    """Pair each trader's buy with their next 'close long' on the same coin: how long they held, what the price did."""
    open_, out = {}, []
    for e in sorted(events, key=lambda e: e["ts"]):
        k = (e["trader"], e["symbol"])
        if e["action"] == "buy" and k not in open_:
            open_[k] = e
        elif e["action"] == "close long" and k in open_:
            b = open_.pop(k)
            h = (datetime.fromisoformat(e["ts"]) - datetime.fromisoformat(b["ts"])).total_seconds() / 3600
            if b["px"]:
                out.append({"hours": h, "move_pct": (e["px"] / b["px"] - 1) * 100})
    if not out:
        return {"trades": 0}
    hs, mv = sorted(x["hours"] for x in out), sorted(x["move_pct"] for x in out)
    return {"trades": len(out), "median_hours": round(hs[len(hs) // 2], 2), "median_move_pct": round(mv[len(mv) // 2], 2),
            "won_share": round(sum(1 for x in mv if x > 0) / len(mv) * 100, 1)}


def versus_us(events, our_trades, lookback_h=24):
    """For each of our buys: had a top trader bought the same coin in the hours before, and how much earlier (and at
    what price)? For each of our sells: had one of them already got out?"""
    by = {}
    for e in events:
        by.setdefault((e["symbol"], e["action"]), []).append(e)
    for v in by.values():
        v.sort(key=lambda e: e["ts"])

    def latest_before(sym, action, t):
        cands = [e for e in by.get((sym, action), []) if t - timedelta(hours=lookback_h) <= datetime.fromisoformat(e["ts"]) <= t]
        return cands[-1] if cands else None
    buys = sells = 0
    lead_b, lead_s, cheaper = [], [], []
    for t in our_trades:
        try:
            ts, px = datetime.fromisoformat(str(t["ts"]).replace("Z", "+00:00")), float(t["price"])
        except (KeyError, TypeError, ValueError):
            continue
        if t.get("side") == "buy":
            buys += 1
            e = latest_before(t["symbol"], "buy", ts)
            if e:
                lead_b.append((ts - datetime.fromisoformat(e["ts"])).total_seconds() / 60)
                if e["px"]:
                    cheaper.append((px / e["px"] - 1) * 100)
        elif t.get("side") == "sell":
            sells += 1
            e = latest_before(t["symbol"], "close long", ts)
            if e:
                lead_s.append((ts - datetime.fromisoformat(e["ts"])).total_seconds() / 60)
    med = lambda v: round(sorted(v)[len(v) // 2], 1) if v else None
    return {"our_buys": buys, "they_bought_first": len(lead_b),
            "they_bought_first_pct": round(len(lead_b) / buys * 100, 1) if buys else None,
            "median_minutes_ahead_on_buys": med(lead_b), "we_paid_more_pct_median": med(cheaper),
            "our_sells": sells, "they_sold_first": len(lead_s),
            "median_minutes_ahead_on_sells": med(lead_s), "lookback_hours": lookback_h}


def _timing_lines(res):
    tb, te, h = res["timing"]["their_buys"], res["timing"]["their_exits"], res["holds"]
    vc, vl = res["vs_contest_bot"], res["vs_lab"]
    out = []
    if tb.get("judged"):
        out.append(f"- **Their buys ({tb['judged']:,}):** {tb['good_pct']}% good timing (rose first), {tb['late_pct']}% late "
                   f"(chased a run-up, then dipped), {tb['wait_pct']}% could have waited. Typical run-up in the hour before "
                   f"their buy: {tb['median_run_up_pct']}%. (Risk unit taken as 5%.)")
    if te.get("judged"):
        out.append(f"- **Their exits ({te['judged']:,}):** {te['too_early_pct']}% too early (price kept rising), "
                   f"{te['good_pct']}% good (price fell), {te['about_right_pct']}% about right"
                   + (f"; when early, it rose another {te['avg_missed_when_early_pct']}% on average." if te.get("avg_missed_when_early_pct") else "."))
    if h.get("trades"):
        out.append(f"- **How long they hold:** median {h['median_hours']} hours over {h['trades']:,} round trips; "
                   f"{h['won_share']}% closed higher than they bought; median move {h['median_move_pct']:+.2f}%.")
    for name, v in (("contest bot", vc), ("lab", vl)):
        if v.get("our_buys"):
            out.append(f"- **Them vs our {name}:** on {v['they_bought_first_pct']}% of our {v['our_buys']} buys, a top trader had "
                       f"bought the same coin in the {v['lookback_hours']} h before, a median of "
                       f"{v['median_minutes_ahead_on_buys']} minutes ahead"
                       + (f", and we paid {v['we_paid_more_pct_median']:+.2f}% vs their price" if v.get("we_paid_more_pct_median") is not None else "")
                       + f". On {v['they_sold_first']} of our {v['our_sells']} sells, one of them had already got out.")
    return "\n".join(out) if out else "Not enough trades yet."
