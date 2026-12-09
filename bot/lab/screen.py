"""The opportunity screen (Brandon, 2026-12-08): "screen every coin every day to see if there was any chance at a 1.5R
or better for the day, and once a week if it were held for the week. Then find the signals so we can get in before
they happen."

Daily screen: for every coin and day, was there a 15-minute close where a trade with the bot's usual stop (R = 2x the
15-minute ATR, 4-12% away) would have reached +1.5R before its stop within 24 hours? Longs and shorts separately.

Weekly screen: the same with daily candles held up to 7 days, with a wider stop (R = 2x the daily ATR, 6-25% away).

Then "what came before": the big-move study's method (learn on the first 60 days, keep only what still works on the
last 30 unseen days) applied to these chances, so the signs found point at real opportunities in risk units, not just
at volatility. Confirmed signs become strategies that sell at +1.5R (stop at -1R), within a day or a week.
"""
import json
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from bot.lab import moves

TARGET = 1.5
WEEK_DAYS = 7
W_STOP_ATR, W_MIN, W_MAX = 2.0, 0.06, 0.25


def daily(rows):
    """rows from moves.samples_r -> {(coin, day): (long chance, short chance)}."""
    out = defaultdict(lambda: [False, False])
    for t, f, lo, sh, sym in rows:
        c = out[(sym, t[:10])]
        c[0] = c[0] or lo
        c[1] = c[1] or sh
    return {k: tuple(v) for k, v in out.items()}


def days_of(b15):
    """15-minute candles -> daily candles (UTC days, complete days only)."""
    by = defaultdict(list)
    for b in b15:
        by[b["t"][:10]].append(b)
    out = []
    for d in sorted(by):
        bs = by[d]
        if len(bs) < 90:              # an unfinished or patchy day
            continue
        out.append({"t": d, "o": bs[0]["o"], "h": max(x["h"] for x in bs), "l": min(x["l"] for x in bs), "c": bs[-1]["c"],
                    "v": sum(x["v"] for x in bs)})
    return out


def weekly_rows(b15_by_coin, timeline=None):
    """One row per coin per day close: (time, features, long chance within a week, short chance, coin). Features: the
    market context known at that close (bot/lab/context.py)."""
    rows = []
    for sym, b15 in b15_by_coin.items():
        d = days_of(b15)
        for i in range(15, len(d) - WEEK_DAYS):
            w, c, nxt = d[i - 14:i + 1], d[i]["c"], d[i + 1:i + 1 + WEEK_DAYS]
            a = moves._atr_pct(w)
            r = min(max((a or 0) * W_STOP_ATR, W_MIN), W_MAX)
            end = datetime.fromisoformat(d[i]["t"]).replace(tzinfo=timezone.utc) + timedelta(days=1)
            f = timeline.ctx(sym, end) if timeline else {}
            rows.append((d[i]["t"] + "T23:59:00Z", f, moves._first_touch(c, nxt, TARGET * r, r),
                         moves._first_touch(1 / c, [{"h": 1 / x["l"], "l": 1 / x["h"]} for x in nxt], TARGET * r, r), sym))
    rows.sort(key=lambda r: r[0])
    return rows


def weekly(rows):
    """{(coin, ISO week): (long chance, short chance)}: any day of that week started one."""
    out = defaultdict(lambda: [False, False])
    for t, f, lo, sh, sym in rows:
        y, wk, _ = datetime.fromisoformat(t[:10]).isocalendar()
        c = out[(sym, f"{y}-W{wk:02d}")]
        c[0] = c[0] or lo
        c[1] = c[1] or sh
    return {k: tuple(v) for k, v in out.items()}


def hours(rows):
    """Share of 15-minute closes that started a long / short chance, by hour of the day (UTC)."""
    n, lo, sh = defaultdict(int), defaultdict(int), defaultdict(int)
    for t, f, l_, s_, sym in rows:
        h = int(t[11:13])
        n[h] += 1
        lo[h] += l_
        sh[h] += s_
    return {h: (round(lo[h] / n[h] * 100, 1), round(sh[h] / n[h] * 100, 1)) for h in sorted(n)}


def _table(cells, period_name, last):
    per = defaultdict(lambda: [0, 0, 0])
    for (sym, p), (lo, sh) in cells.items():
        x = per[p]
        x[0] += 1
        x[1] += lo
        x[2] += sh
    lines = [f"| {period_name} | Coins | Long chance | Short chance |", "|---|---|---|---|"]
    for p in sorted(per)[-last:]:
        n, lo, sh = per[p]
        lines.append(f"| {p} | {n} | {lo} ({lo / n * 100:.0f}%) | {sh} ({sh / n * 100:.0f}%) |")
    return lines


def _by_coin(cells, top=12):
    c = defaultdict(lambda: [0, 0, 0])
    for (sym, p), (lo, sh) in cells.items():
        x = c[sym]
        x[0] += 1
        x[1] += lo
        x[2] += sh
    rows = sorted(c.items(), key=lambda kv: -(kv[1][1] + kv[1][2]) / kv[1][0])
    pick = rows[:top] + (rows[-5:] if len(rows) > top + 5 else [])
    lines = ["| Coin | Periods | Long chance | Short chance |", "|---|---|---|---|"]
    for sym, (n, lo, sh) in pick:
        lines.append(f"| {sym.split('/')[0]} | {n} | {lo / n * 100:.0f}% | {sh / n * 100:.0f}% |")
    return lines


def _signs(res, flipped):
    if res.get("error"):
        return ["Not enough history yet."]
    lines = ["| When... | Chance this much likelier (learn / check) | Long vs short chance (check) | Times seen (check) |",
             "|---|---|---|---|"]
    for c in res.get("confirmed", [])[:8]:
        lines.append(f"| {moves.describe(c['conds'], flipped)} | {c['jump_lift_learn']}x / {c['jump_lift_check']}x | "
                     f"{c['jump_pct_check']}% vs {c['drop_pct_check']}% | {c['n_check']} |")
    if len(lines) == 2:
        lines.append("| nothing held up on the unseen days | | | |")
    return lines


def write(folder, day_cells, week_cells, hrs, res_day, res_day_short, res_week, res_week_short):
    folder.mkdir(parents=True, exist_ok=True)
    tot = lambda cells, k: round(sum(v[k] for v in cells.values()) / max(1, len(cells)) * 100, 1)
    best_h = sorted(hrs.items(), key=lambda kv: -(kv[1][0] + kv[1][1]))[:4]
    lines = ["# The opportunity screen", "",
             "Every coin, every day: was there a chance at **+1.5R or better** (R = the distance to the bot's usual stop: "
             "2x the 15-minute ATR, 4-12%), reached before the stop, within 24 hours? And every week, holding up to 7 "
             "days with a wider stop (2x the daily ATR, 6-25%)? Then: what showed up before those chances, found on "
             "the first 60 days and kept only if it still worked on the last 30 unseen days.", "",
             f"**Daily:** {tot(day_cells, 0)}% of coin-days had a long chance, {tot(day_cells, 1)}% a short chance. "
             f"**Weekly:** {tot(week_cells, 0)}% of coin-weeks had a long chance, {tot(week_cells, 1)}% a short chance.", "",
             "Best starting hours (UTC; share of 15-minute closes that began a long / short chance): "
             + ", ".join(f"{h}:00 {lo}% / {sh}%" for h, (lo, sh) in best_h) + ".", "",
             "## Daily screen, last 21 days", ""] + _table(day_cells, "Day", 21) + [
             "", "## Weekly screen", ""] + _table(week_cells, "Week", 14) + [
             "", "## Which coins give the most chances (daily)", ""] + _by_coin(day_cells) + [
             "", "## What came before a daily long chance (1.5R within a day)", ""] + _signs(res_day, False) + [
             "", "## What came before a daily short chance", ""] + _signs(res_day_short, True) + [
             "", "## What came before a weekly long chance (1.5R within a week, from the day's close)", ""] + _signs(res_week, False) + [
             "", "## What came before a weekly short chance", ""] + _signs(res_week_short, True) + [
             "", "Confirmed signs become lab strategies that sell at +1.5R with the stop at -1R (O/Q ids for the daily "
             "version, V/U for the weekly one). Chances overlap (one move can be caught from several closes), so the "
             "percentages describe how often opportunities exist, not how many separate trades there were.", ""]
    (folder / "README.md").write_text("\n".join(lines))
    (folder / "results.json").write_text(json.dumps(
        {"daily": {f"{k[0]}|{k[1]}": v for k, v in day_cells.items()}, "weekly": {f"{k[0]}|{k[1]}": v for k, v in week_cells.items()},
         "hours": hrs, "signs": {"day": res_day.get("confirmed", []), "day_short": res_day_short.get("confirmed", []),
                                 "week": res_week.get("confirmed", []), "week_short": res_week_short.get("confirmed", [])}},
        indent=1))
