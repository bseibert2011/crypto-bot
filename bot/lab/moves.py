"""What shows up before big moves? The lab's study of early signs, run daily by the lab job.

A "jump" is a coin trading 4%+ above a 15-minute close within the next hour; a "drop" is 4%+ below it. For every
15-minute close of every coin over the 90 days, we record a few early signs (below) using only what was known at
that moment, and whether a jump or drop followed.

Honest by design: signs are found on the first 60 days ("learn") and then checked on the last 30 ("check"), which
the search never saw. A sign only counts if it still works on the check days. And since a sign that predicts
*any* big move (up or down) is no use for buying, each one shows how much likelier a jump is than a drop.

The same features() function drives the "early_signs" strategies, so what the study measured is what they trade.
"""
import json
from datetime import datetime, timedelta
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

from bot.lab.signals import rsi

MOVE = 0.04            # 4%
AHEAD = 4              # within the next 4 candles (1 hour)
MIN_LEARN, MIN_CHECK = 300, 60

PLAIN = {
    "vol_ratio": ("volume in the last 15 min vs normal", "x"),
    "vol_trend": ("volume over the last 45 min vs normal", "x"),
    "squeeze": ("how quiet the price has been (last 2 h range vs last 12 h)", "x"),
    "from_high": ("distance from the 5-hour high", "%"),
    "mom_1h": ("price change over the last hour", "%"),
    "mom_4h": ("price change over the last 4 hours", "%"),
    "rsi": ("RSI (0-100: low = oversold, high = overbought)", ""),
    "green_run": ("up candles in a row", ""),
    "btc_4h": ("Bitcoin's change over the last 4 hours", "%"),
    "hour": ("hour of the day (UTC)", "h"),
    # calendar (panel 2026-12-09): known in advance, so never a peek ahead
    "weekday": ("day of the week (0 = Monday, UTC)", ""),
    "dom": ("day of the month (UTC)", ""),
    "days_to_month_end": ("days left in the month (0 = last day, UTC)", ""),
    "et_hour": ("hour of the day in New York (daylight saving included)", "h"),
    # market context (bot/lab/context.py)
    "funding": ("funding rate per hour (+ = longs crowded)", "bp"),
    "premium": ("futures price vs spot", "%"),
    "fng": ("Fear & Greed index", ""),
    "ret7": ("coin's change over 7 days", "%"),
    "ret30": ("coin's change over 30 days", "%"),
    "rank7": ("rank vs our other coins by 7-day change (1 = strongest)", "r"),
    "btc_regime": ("Bitcoin vs its 50-day average", "%"),
    "ma50": ("coin vs its 50-day average", "%"),
    "dhigh20": ("yesterday's close vs the 20-day high", "%"),
    "vol_d": ("daily swings, last 3 days vs last 30", "x"),
    # stock market (vs the previous session's close; last session's number outside market hours)
    "spx_day": ("S&P 500 today", "%"),
    "ndx_day": ("Nasdaq 100 today", "%"),
    "dow_day": ("Dow today", "%"),
    "small_day": ("small-cap stocks (Russell 2000) today", "%"),
    "spx_1h": ("S&P 500 over the last hour (market open)", "%"),
    "vix_day": ("VIX fear gauge today", "%"),
    "dxy_day": ("US dollar today", "%"),
    "tnx_day": ("10-year Treasury yield today", "%"),
    "coin_day": ("Coinbase stock today", "%"),
    "mstr_day": ("MicroStrategy stock today", "%"),
    "ibit_day": ("Bitcoin ETF (IBIT) today", "%"),
    "oi_2h": ("open interest (borrowed money in the coin) over the last 2 hours", "%"),
    "oi_24h": ("open interest (borrowed money in the coin) over the last 24 hours", "%"),
}
STOCK_FEATURES = ["spx_day", "ndx_day", "dow_day", "small_day", "spx_1h", "vix_day", "dxy_day", "tnx_day", "coin_day",
                  "mstr_day", "ibit_day"]
CAL_FEATURES = ["weekday", "dom", "days_to_month_end", "et_hour"]
# fixed bins for measurements whose natural groups aren't quantiles (bins are [low, high))
EDGES = {"hour": [6, 12, 18], "weekday": [1, 2, 3, 4, 5], "dom": [4, 11, 18, 25], "days_to_month_end": [1, 3, 8],
         "et_hour": [4, 9, 12, 16, 20]}
ET = ZoneInfo("America/New_York")
CTX_FEATURES = ["funding", "premium", "fng", "ret7", "ret30", "rank7", "btc_regime", "ma50", "dhigh20", "vol_d"] + STOCK_FEATURES + ["oi_2h", "oi_24h"]


def _tr(b, prev_c):
    return max(b["h"] - b["l"], abs(b["h"] - prev_c), abs(b["l"] - prev_c))


@lru_cache(maxsize=20000)
def calendar(t):
    """Calendar measurements of a candle's start time ("YYYY-MM-DDTHH:MM:SSZ", UTC)."""
    dt = datetime.fromisoformat(t.replace("Z", "+00:00"))
    nxt = (dt.replace(day=28) + timedelta(days=4)).replace(day=1)          # the 1st of next month
    return {"weekday": float(dt.weekday()), "dom": float(dt.day), "days_to_month_end": float((nxt.date() - dt.date()).days - 1),
            "et_hour": float(dt.astimezone(ET).hour)}


def features(b15, frac=1.0, btc_4h=None, ctx=None):
    """Early signs from recent 15-minute candles (oldest first; the last may still be forming). None if too short."""
    if len(b15) < 57:
        return None
    last, prior = b15[-1], b15[-21:-1]
    avg = sum(x["v"] for x in prior) / 20
    trs = [_tr(b15[i], b15[i - 1]["c"]) for i in range(len(b15) - 56, len(b15))]
    recent, older = sum(trs[-8:]) / 8, sum(trs[:48]) / 48
    hi20 = max(x["h"] for x in prior)
    green = 0
    for x in reversed(b15):
        if x["c"] > x["o"]:
            green += 1
        else:
            break
    f = frac if frac > 0 else 1.0
    return {
        "vol_ratio": last["v"] / (avg * f) if avg > 0 else 0.0,
        "vol_trend": (sum(x["v"] for x in b15[-3:]) / 3) / avg if avg > 0 else 0.0,
        "squeeze": recent / older if older > 0 else 1.0,
        "from_high": last["c"] / hi20 - 1 if hi20 else 0.0,
        "mom_1h": last["c"] / b15[-5]["c"] - 1 if b15[-5]["c"] else 0.0,
        "mom_4h": last["c"] / b15[-17]["c"] - 1 if b15[-17]["c"] else 0.0,
        "rsi": rsi([x["c"] for x in b15[-16:]]) or 50.0,
        "green_run": float(green),
        "btc_4h": btc_4h if btc_4h is not None else 0.0,
        "hour": float(int(last["t"][11:13])),
        **calendar(last["t"]),
        **{k: (ctx or {}).get(k) for k in CTX_FEATURES},
    }


def samples(b15_by_coin, timeline=None, move=MOVE, ahead=AHEAD, every=1):
    """One row per 15-minute close per coin (or every n-th): (time, features, jumped, dropped)."""
    btc = {b["t"]: b["c"] for b in b15_by_coin.get("BTC/USD", [])}
    out = []
    for sym, b in b15_by_coin.items():
        for i in range(57, len(b) - ahead, every):
            w = b[i - 56:i + 1]
            t = b[i]["t"]
            past = (w[-17]["t"] if len(w) >= 17 else None)
            b4 = btc[t] / btc[past] - 1 if t in btc and past in btc and btc[past] else None
            ctx = timeline.ctx(sym, datetime.fromisoformat(t.replace("Z", "+00:00")) + timedelta(minutes=15)) if timeline else None
            f = features(w, 1.0, b4, ctx)
            c, nxt = b[i]["c"], b[i + 1:i + 1 + ahead]
            out.append((t, f, max(x["h"] for x in nxt) >= c * (1 + move), min(x["l"] for x in nxt) <= c * (1 - move)))
    out.sort(key=lambda r: r[0])
    return out


def _first_touch(c, nxt, up, down):
    """True if the price reached c*(1+up) before c*(1-down) in these candles (a candle touching both counts as down)."""
    for x in nxt:
        if x["l"] <= c * (1 - down):
            return False
        if x["h"] >= c * (1 + up):
            return True
    return False


def _atr_pct(w, period=14):
    trs = [max(w[i]["h"] - w[i]["l"], abs(w[i]["h"] - w[i - 1]["c"]), abs(w[i]["l"] - w[i - 1]["c"])) for i in range(len(w) - period, len(w))]
    return (sum(trs) / period) / w[-1]["c"] if w[-1]["c"] else None


def samples_r(b15_by_coin, timeline=None, target=1.5, ahead=96, every=2, stop_atr=2.0, stop_min=0.04, stop_max=0.12):
    """Brandon (2026-12-08): was there a chance at 1.5R or better? One row per 15-minute close per coin (every n-th):
    (time, features, long chance, short chance, coin). A chance = a trade started at that close with the bot's usual
    stop (2x the 15-minute ATR, 4-12% away; R = that distance) would have reached 1.5R in profit before hitting the stop,
    within `ahead` candles (96 = 24 hours). Short chance: the same with prices falling."""
    btc = {b["t"]: b["c"] for b in b15_by_coin.get("BTC/USD", [])}
    out = []
    for sym, b in b15_by_coin.items():
        for i in range(57, len(b) - ahead, every):
            w = b[i - 56:i + 1]
            t = b[i]["t"]
            past = w[-17]["t"]
            b4 = btc[t] / btc[past] - 1 if t in btc and past in btc and btc[past] else None
            ctx = timeline.ctx(sym, datetime.fromisoformat(t.replace("Z", "+00:00")) + timedelta(minutes=15)) if timeline else None
            f = features(w, 1.0, b4, ctx)
            a = _atr_pct(w)
            r = min(max((a or 0) * stop_atr, stop_min), stop_max)
            c, nxt = b[i]["c"], b[i + 1:i + 1 + ahead]
            out.append((t, f, _first_touch(c, nxt, target * r, r),
                        _first_touch(1 / c, [{"h": 1 / x["l"], "l": 1 / x["h"]} for x in nxt], target * r, r), sym))
    out.sort(key=lambda r: r[0])
    return out


def _rates(rows):
    n = len(rows)
    return n, (sum(r[2] for r in rows) / n if n else 0.0), (sum(r[3] for r in rows) / n if n else 0.0)


def _match(f, conds):
    return all(f.get(k) is not None and lo <= f[k] < hi for k, lo, hi in conds)


def _cell(conds, learn, check, base):
    nl, jl, dl = _rates([r for r in learn if _match(r[1], conds)])
    nc, jc, dc = _rates([r for r in check if _match(r[1], conds)])
    return {"conds": [list(c) for c in conds], "n_learn": nl, "n_check": nc,
            "jump_lift_learn": round(jl / base["jl"], 2) if base["jl"] else None,
            "jump_lift_check": round(jc / base["jc"], 2) if base["jc"] else None,
            "jump_pct_check": round(jc * 100, 2), "drop_pct_check": round(dc * 100, 2),
            "up_vs_down_check": round(jc / dc, 2) if dc else (99.0 if jc else None)}


def study(b15_by_coin, learn_share=2 / 3, timeline=None, move=MOVE, ahead=AHEAD, every=1):
    rows = samples(b15_by_coin, timeline, move, ahead, every)
    return study_rows(rows, learn_share, move, ahead)


def study_rows(rows, learn_share=2 / 3, move=MOVE, ahead=AHEAD, keys=None, min_learn=MIN_LEARN, min_check=MIN_CHECK):
    """The study on ready-made rows (time, features, jumped, dropped, ...). keys: limit the measurements tested."""
    MIN_LEARN, MIN_CHECK = min_learn, min_check
    if len(rows) < 1000:
        return {"error": "not enough history", "samples": len(rows)}
    cut = rows[int(len(rows) * learn_share)][0]
    learn = [r for r in rows if r[0] < cut]
    check = [r for r in rows if r[0] >= cut]
    _, jl, dl = _rates(learn)
    _, jc, dc = _rates(check)
    base = {"jl": jl, "jc": jc}
    singles = []
    for k in (keys or PLAIN):
        vals = sorted(r[1][k] for r in learn if r[1].get(k) is not None)
        if len(vals) < MIN_LEARN:
            continue
        edges = EDGES.get(k) or [vals[int(len(vals) * q)] for q in (0.2, 0.4, 0.6, 0.8)]
        bounds = [-1e18] + sorted(set(edges)) + [1e18]
        for lo, hi in zip(bounds, bounds[1:]):
            cell = _cell([(k, lo, hi)], learn, check, base)
            if cell["n_learn"] >= MIN_LEARN:
                singles.append(cell)
    good = sorted((s for s in singles if (s["jump_lift_learn"] or 0) >= 1.3), key=lambda s: -s["jump_lift_learn"])[:10]
    combos = []
    for i, a in enumerate(good):
        for b in good[i + 1:]:
            if a["conds"][0][0] == b["conds"][0][0]:
                continue
            cell = _cell([tuple(a["conds"][0]), tuple(b["conds"][0])], learn, check, base)
            if cell["n_learn"] >= MIN_LEARN // 2:
                combos.append(cell)

    def holds(c):        # learned AND still works on the unseen days, and favours jumps over drops
        return (c["n_check"] >= MIN_CHECK and (c["jump_lift_learn"] or 0) >= 1.3 and (c["jump_lift_check"] or 0) >= 1.3
                and (c["up_vs_down_check"] or 0) >= 1.1)
    rank = lambda c: -min(c["jump_lift_learn"] or 0, c["jump_lift_check"] or 0) * min(c["up_vs_down_check"] or 0, 2)
    singles.sort(key=rank)
    combos.sort(key=rank)
    return {"move_pct": move * 100, "within_min": ahead * 15, "samples": len(rows), "learn_until": cut,
            "jump_pct_learn": round(jl * 100, 2), "drop_pct_learn": round(dl * 100, 2),
            "jump_pct_check": round(jc * 100, 2), "drop_pct_check": round(dc * 100, 2),
            "confirmed": [c for c in combos + singles if holds(c)][:12],
            "singles": singles[:30], "combos": combos[:30]}


FLIPPED = {"mom_1h", "mom_4h", "btc_4h", "from_high", "ret7", "ret30", "btc_regime", "ma50", "dhigh20", *STOCK_FEATURES}
NEGATED = {"funding", "premium"}


def _real(k, lo, hi):
    """Bounds measured on upside-down prices, turned back into real-price terms (for the study of drops)."""
    inv = lambda v: v if abs(v) >= 1e17 else 1 / (1 + v) - 1
    if k in FLIPPED:                            # a +x% move upside down is a fall in real prices; order swaps
        return inv(hi) if hi < 1e17 else -1e18, inv(lo) if lo > -1e17 else 1e18
    if k in ("rsi", "fng"):
        return (100 - hi if hi < 1e17 else -1e18), (100 - lo if lo > -1e17 else 1e18)
    if k == "rank7":
        return (1 - hi if hi < 1e17 else -1e18), (1 - lo if lo > -1e17 else 1e18)
    if k in NEGATED:
        return (-hi if hi < 1e17 else -1e18), (-lo if lo > -1e17 else 1e18)
    return lo, hi


def describe(conds, flipped=False):
    """Plain English. flipped=True: the conditions were measured on upside-down prices (the drops study)."""
    parts = []
    for k, lo, hi in conds:
        if flipped:
            lo, hi = _real(k, lo, hi)
            k_name = {"from_high": ("distance above the 5-hour low", "%"), "green_run": ("down candles in a row", ""),
                      "dhigh20": ("yesterday's close vs the 20-day low", "%")}.get(k)
        else:
            k_name = None
        name, unit = k_name or PLAIN[k]
        fmt = (lambda v: f"{v * 100:+.1f}%") if unit == "%" else (lambda v: f"{v:.2f}x") if unit == "x" else \
            (lambda v: f"{v * 1e4:+.2f} bp") if unit == "bp" else (lambda v: f"{v:.2f}") if unit == "r" else (lambda v: f"{v:.0f}")
        if lo <= -1e17:
            parts.append(f"{name} under {fmt(hi)}")
        elif hi >= 1e17:
            parts.append(f"{name} {fmt(lo)} or more")
        else:
            parts.append(f"{name} {fmt(lo)} to {fmt(hi)}")
    return " and ".join(parts)


def _within(minutes):
    return f"{minutes} minutes" if minutes < 120 else f"{minutes // 60} hours"


def write_report(res, folder, title="What comes before big moves", move_word=("jump", "drop"), flipped=False):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(res, indent=1))
    if res.get("error"):
        (folder / "README.md").write_text(f"# {title}\n\nNot enough history yet ({res['samples']} samples).\n")
        return
    up, down = move_word
    d = lambda conds: describe(conds, flipped)
    lines = ["# " + title, "",
             f"Every 15-minute close of every coin over the last 90 days ({res['samples']:,} moments). A {up} = trading "
             f"{res['move_pct']:.0f}%+ {'lower' if flipped else 'higher'} within {_within(res['within_min'])}; the opposite = {res['move_pct']:.0f}%+ {'higher' if flipped else 'lower'}. "
             f"Normally a {up} follows {res['jump_pct_check']}% of the time and a {down} {res['drop_pct_check']}% (last 30 days).", "",
             f"Signs were found on the days before {res['learn_until'][:10]} and checked on the 30 days after, which the search "
             f"never saw. Only signs that still worked there, and made a {up} likelier than a {down}, are listed as confirmed.", "",
             "## Confirmed early signs", "",
             f"| When... | {up.title()} this much likelier (learn / check) | {up.title()} vs {down} (check) | Times seen (check) |", "|---|---|---|---|"]
    for c in res["confirmed"]:
        lines.append(f"| {d(c['conds'])} | {c['jump_lift_learn']}x / {c['jump_lift_check']}x | "
                     f"{c['jump_pct_check']}% vs {c['drop_pct_check']}% | {c['n_check']} |")
    if not res["confirmed"]:
        lines.append("| none yet | | | |")
    lines += ["", "## All signs tested (single)", "", f"| When... | Learn | Check | {up.title()} vs {down} (check) |", "|---|---|---|---|"]
    for c in res["singles"]:
        lines.append(f"| {d(c['conds'])} | {c['jump_lift_learn']}x | {c['jump_lift_check']}x | {c['jump_pct_check']}% vs {c['drop_pct_check']}% |")
    (folder / "README.md").write_text("\n".join(lines) + "\n")


class Flipped:
    """A Timeline seen upside down, for the study of drops (matches what short strategies see)."""

    def __init__(self, tl):
        self.tl = tl

    def ctx(self, s, now):
        from bot.lab.shorts import flip_ctx
        return flip_ctx(self.tl.ctx(s, now))
