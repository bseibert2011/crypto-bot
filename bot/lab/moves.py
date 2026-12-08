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
from datetime import timedelta
from pathlib import Path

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
}


def _tr(b, prev_c):
    return max(b["h"] - b["l"], abs(b["h"] - prev_c), abs(b["l"] - prev_c))


def features(b15, frac=1.0, btc_4h=None):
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
    }


def samples(b15_by_coin):
    """One row per 15-minute close per coin: (time, features, jumped, dropped)."""
    btc = {b["t"]: b["c"] for b in b15_by_coin.get("BTC/USD", [])}
    out = []
    for sym, b in b15_by_coin.items():
        for i in range(57, len(b) - AHEAD):
            w = b[i - 56:i + 1]
            t = b[i]["t"]
            past = (w[-17]["t"] if len(w) >= 17 else None)
            b4 = btc[t] / btc[past] - 1 if t in btc and past in btc and btc[past] else None
            f = features(w, 1.0, b4)
            c, nxt = b[i]["c"], b[i + 1:i + 1 + AHEAD]
            out.append((t, f, max(x["h"] for x in nxt) >= c * (1 + MOVE), min(x["l"] for x in nxt) <= c * (1 - MOVE)))
    out.sort(key=lambda r: r[0])
    return out


def _rates(rows):
    n = len(rows)
    return n, (sum(r[2] for r in rows) / n if n else 0.0), (sum(r[3] for r in rows) / n if n else 0.0)


def _match(f, conds):
    return all(lo <= f[k] < hi for k, lo, hi in conds)


def _cell(conds, learn, check, base):
    nl, jl, dl = _rates([r for r in learn if _match(r[1], conds)])
    nc, jc, dc = _rates([r for r in check if _match(r[1], conds)])
    return {"conds": [list(c) for c in conds], "n_learn": nl, "n_check": nc,
            "jump_lift_learn": round(jl / base["jl"], 2) if base["jl"] else None,
            "jump_lift_check": round(jc / base["jc"], 2) if base["jc"] else None,
            "jump_pct_check": round(jc * 100, 2), "drop_pct_check": round(dc * 100, 2),
            "up_vs_down_check": round(jc / dc, 2) if dc else (99.0 if jc else None)}


def study(b15_by_coin, learn_share=2 / 3):
    rows = samples(b15_by_coin)
    if len(rows) < 1000:
        return {"error": "not enough history", "samples": len(rows)}
    cut = rows[int(len(rows) * learn_share)][0]
    learn = [r for r in rows if r[0] < cut]
    check = [r for r in rows if r[0] >= cut]
    _, jl, dl = _rates(learn)
    _, jc, dc = _rates(check)
    base = {"jl": jl, "jc": jc}
    singles = []
    for k in PLAIN:
        vals = sorted(r[1][k] for r in learn)
        edges = [vals[int(len(vals) * q)] for q in (0.2, 0.4, 0.6, 0.8)] if k != "hour" else [6, 12, 18]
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
    return {"move_pct": MOVE * 100, "within_min": AHEAD * 15, "samples": len(rows), "learn_until": cut,
            "jump_pct_learn": round(jl * 100, 2), "drop_pct_learn": round(dl * 100, 2),
            "jump_pct_check": round(jc * 100, 2), "drop_pct_check": round(dc * 100, 2),
            "confirmed": [c for c in combos + singles if holds(c)][:12],
            "singles": singles[:30], "combos": combos[:30]}


FLIPPED = {"mom_1h", "mom_4h", "btc_4h", "from_high"}


def _real(k, lo, hi):
    """Bounds measured on upside-down prices, turned back into real-price terms (for the study of drops)."""
    inv = lambda v: v if abs(v) >= 1e17 else 1 / (1 + v) - 1
    if k in FLIPPED:                            # a +x% move upside down is a fall in real prices; order swaps
        return inv(hi) if hi < 1e17 else -1e18, inv(lo) if lo > -1e17 else 1e18
    if k == "rsi":
        return (100 - hi if hi < 1e17 else -1e18), (100 - lo if lo > -1e17 else 1e18)
    return lo, hi


def describe(conds, flipped=False):
    """Plain English. flipped=True: the conditions were measured on upside-down prices (the drops study)."""
    parts = []
    for k, lo, hi in conds:
        if flipped:
            lo, hi = _real(k, lo, hi)
            k_name = {"from_high": ("distance above the 5-hour low", "%"), "green_run": ("down candles in a row", "")}.get(k)
        else:
            k_name = None
        name, unit = k_name or PLAIN[k]
        fmt = (lambda v: f"{v * 100:+.1f}%") if unit == "%" else (lambda v: f"{v:.2f}x") if unit == "x" else (lambda v: f"{v:.0f}")
        if lo <= -1e17:
            parts.append(f"{name} under {fmt(hi)}")
        elif hi >= 1e17:
            parts.append(f"{name} {fmt(lo)} or more")
        else:
            parts.append(f"{name} {fmt(lo)} to {fmt(hi)}")
    return " and ".join(parts)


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
             f"{res['move_pct']:.0f}%+ {'lower' if flipped else 'higher'} within {res['within_min']} minutes; the opposite = {res['move_pct']:.0f}%+ {'higher' if flipped else 'lower'}. "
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
