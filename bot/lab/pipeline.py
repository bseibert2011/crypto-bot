"""The idea pipeline (Brandon, 2026-12-10): "everytime an idea doesn't work I want an agent to look it over to try
and figure out how to make it work, then we retest it. Simple short tests first; if it works it goes on to a more
complex test; if it doesn't it gets reviewed. You make a rule for when enough is enough."

  1. An idea fails: an active strategy is retired, or a new idea picked the right side but lost (a near miss).
  2. Review: the idea's failure is diagnosed (wrong side, right side but exits or costs, no edge, one kind of market)
     and turned into fixes, each one change set BEFORE it is tested: the other side, a bigger chart, another exit, a
     wider stop, limit buys, only some market states. The idea rescuer (an AI agent, lab/pipeline/suggestions.json)
     adds its own fixes; those are tried first.
  3. Quick test: the fixes run in the next daily 90-day test, next to the random-entry controls.
  4. A fix that passes joins the lab and is marked for the 2-year check, then the deep check (since 2020), then
     live paper trading, then a proposal for the contest bot (docs/lab.md).
  5. Enough is enough: an idea is shelved after MAX_ROUNDS rounds of fixes with none passing, or at once when its
     entries show no direction at all, either side, on any chart (nothing to fix). Shelved ideas stay listed in
     lab/pipeline/README.md with what was tried, and the rescuer can reopen one with a new kind of fix (one reopen).
"""
import copy
import json
from pathlib import Path

MAX_ROUNDS = 3               # rounds of fixes before an idea is shelved
PER_ROUND = 5                # fixes per round
MAX_FIXES_PER_DAY = 30       # keeps the daily job's run time in check
MAX_NEW_PER_DAY = 6          # new ideas entering review per day (retired ones first, then the best near misses)
QUICK = {"closed": 20, "profit_factor": 1.1}
NO_SIGNAL = 0.15             # % per trade before costs: closer to random than this, either way, is "no direction"
REOPEN_MAX = 1
SAT_OUT = 5                  # a half with fewer closed trades than this was sat out (same line as the 2-year check)
SAT_OUT_LOSS = -1.0          # ... and may lose at most this much (%), so a couple of bad trades can't hide there
GATE_EDGE = 0.3              # % per trade after costs a gated fix that sat out a half must beat random entries of its side
                             # opened the same days (+-1) by (same 0.3 bar as "picks the right side" in diagnose)
GATE_RAND_MIN = 10           # random trades needed on those days to judge; fewer: judged as before

# market states as a "when" gate on Bitcoin's distance from its 50-day average (bot/lab/context.py btc_regime)
GATES = {"not in a downtrend": [["btc_regime", -0.05, 1e18]], "only in an uptrend": [["btc_regime", 0.03, 1e18]],
         "only in a downtrend": [["btc_regime", -1e18, -0.03]], "only in a flat market": [["btc_regime", -0.05, 0.05]]}
BOUNCE_EXIT = {"take_profit_r": 2.0, "trail_start_r": 99, "time_stop_hours": 72, "time_stop_min_gain": 1.0}
RUNNER_EXIT = {"trail_start_r": 1.0, "trail_atr": [[0.0, 3.5], [0.10, 4.5], [0.25, 5.5]], "time_stop_hours": 168,
               "time_stop_min_gain": 0.0, "take_profit_r": None}
NO_CHART = {"early_signs", "smart_money", "us_close_fade", "random", "trend_daily", "btc_lead"}


def load(folder):
    try:
        return json.loads((folder / "ideas.json").read_text())
    except (OSError, ValueError):
        return {"ideas": {}}


def suggestions(folder):
    """The idea rescuer's fixes: [{"id", "root", "what", "why", "set"}] (set = changes to the strategy's settings)."""
    try:
        return json.loads((folder / "suggestions.json").read_text()).get("suggestions", [])
    except (OSError, ValueError):
        return []


def gross(r):
    """Before-costs move its way 24 h after entry, % per trade (None if unknown)."""
    return ((((r or {}).get("entry_exit") or {}).get("gross") or {}).get("24h") or {}).get("all")


def diagnose(r, rand):
    """What went wrong, from a 90-day result: "wrong side", "exits or costs", "no edge" or "unknown"."""
    g = gross(r)
    if g is None or rand is None:
        return "unknown"
    if g < rand - 0.3:
        return "wrong side"
    if g > rand + 0.3:
        return "exits or costs"
    return "no edge"


def gated(st):
    """True when the settings switch trading on and off by the market's state (set before testing): "states",
    "regime", or a "when" condition on Bitcoin's trend (btc_regime)."""
    st = st or {}
    return bool(st.get("states") or st.get("regime")
                or any(c and c[0] == "btc_regime" for c in (st.get("when") or []) if isinstance(c, (list, tuple))))


def quick_pass(r, gate=False):
    """The simple short test: 90 days, 20+ trades, made money in both halves, profit factor 1.1+.
    gate=True (a market-state gate set before testing, e.g. "only in an uptrend"): a half it sat out by design
    (fewer than SAT_OUT closed trades, losing no more than SAT_OUT_LOSS) doesn't count against it, like the 2-year
    check's sat-out periods; the half it traded must still make money. (Rescuer 2026-12-11: every "only in an uptrend"
    fix made +20-37% on 45-71 trades in the rising first half, then sat out the falling second half at 0.0%, and was
    failed for it. The 2-year and deep checks, with random twins under the same gate, then judge it properly.)"""
    if not (r and (r.get("closed") or 0) >= QUICK["closed"] and (r.get("profit_factor") or 0) >= QUICK["profit_factor"]
            and (r.get("return_pct") or 0) > 0):
        return False
    h = [(r.get("first_half_pct") or 0, r.get("first_half_closed")), (r.get("second_half_pct") or 0, r.get("second_half_closed"))]
    if all(pct > 0 for pct, _ in h):
        return True
    if not gate:
        return False
    sat = [pct >= SAT_OUT_LOSS and n is not None and n < SAT_OUT for pct, n in h]
    return any(sat) and all(pct > 0 or s for (pct, _), s in zip(h, sat))


def _closed(trades):
    """[(entry day, result % after costs)] of a 90-day test's closed trades (engine trade rows, oldest first)."""
    from datetime import datetime
    out, opened = [], {}
    for t in trades or []:
        if t.get("side") in ("buy", "short"):
            opened[t.get("symbol")] = t
        elif t.get("side") in ("sell", "cover") and t.get("pnl") is not None and t.get("symbol") in opened:
            o = opened.pop(t["symbol"])
            pct = t.get("pnl_pct")
            pct = pct * 100 if pct is not None else (t["pnl"] / o["dollars"] * 100 if o.get("dollars") else None)
            if pct is not None:
                out.append((datetime.fromisoformat(str(o["ts"]).replace("Z", "+00:00")).date(), pct))
    return out


def same_days_edge(mine, rand):
    """A gated strategy's average trade (% after costs) minus the average of random entries of its side opened the
    same days (+-1 day): what it made beyond the market of the days its gate let it trade. None if too few to judge.
    (Rescuer 2026-12-12: of 13 market-gated fixes that passed by sitting out a half and whose trades we could check,
    6 - every MD2 and G3 fix - averaged within 0.5% a trade of random shorts opened the same days (-0.49 to +0.20):
    their pass was the falling market, not the entries. The other 7 beat random by +0.8 to +3.0 a trade.)"""
    mine, rand = _closed(mine), _closed(rand)
    days = {d for d, _ in mine}
    near = [p for d, p in rand if any(abs((d - x).days) <= 1 for x in days)]
    if not mine or len(near) < GATE_RAND_MIN:
        return None
    return sum(p for _, p in mine) / len(mine) - sum(near) / len(near)


def placebo(s):
    """A placebo control (the panel's US-close placebo hours, UC3-UC6): it exists to show what luck looks like, so
    there is nothing to rescue. Rescuer 2026-12-12: UC5/UC6 took 10 of the day's 30 test slots with 6 trades each in
    90 days, and a fix of the UC4 placebo "passed"."""
    return "placebo" in str((s or {}).get("name", "")).lower()


def live_only(s):
    """No 90-day test can replay it (follows live trader feeds, or looks every minute): only live trading judges it.
    Same rule as bot/lab/manage.py live_only."""
    return s.get("family") == "smart_money" or s.get("check_every") not in (5, 15)


def menu(base, why, best_exit=None):
    """The mechanical fixes for a diagnosis, most promising first: [(what, settings changes)]."""
    st, fam = base.get("set", {}), base.get("family")
    short = st.get("side") == "short"
    other = {"side": None if short else "short"}
    charts = [] if fam in NO_CHART or st.get("chart", 15) != 15 else [("read 1-hour candles", {"chart": 60}),
                                                                      ("read 4-hour candles", {"chart": 240})]
    bigger_stop = {"stop_atr": round((st.get("stop_atr") or 2.0) * 1.5, 2),
                   "stop_max": round(min(0.3, (st.get("stop_max") or 0.08) * 1.5), 3)}
    exits = [("sell at 2x the risk (fixed target)", BOUNCE_EXIT), ("let winners run (trailing stop)", RUNNER_EXIT)]
    if best_exit:
        exits.insert(0, (f"the exit its own trades liked best ({best_exit})", {"_exit": best_exit}))
    gates = [(f"trade {k}", {"when": v}) for k, v in GATES.items()]
    if why == "wrong side":
        out = [("bet the other way", other)] + [(f"bet the other way, {w}", {**other, **c}) for w, c in charts] \
            + [(f"bet the other way, {w}", {**other, **c}) for w, c in exits]
    elif why == "exits or costs":
        out = exits + charts + [("wider stop (x1.5)", bigger_stop), ("limit buys (cheaper, may not fill)", {"entry_order": "limit"})] \
            + gates
    else:                                    # no edge or unknown: a different view of the same idea
        out = charts + gates + [("bet the other way", other)] + exits + [("wider stop (x1.5)", bigger_stop)]
    return out


def make_fix(base, what, changes, root, rnd, sid, today, why, by="review"):
    s = copy.deepcopy(base)
    st = s.setdefault("set", {})
    for k, v in changes.items():
        if k == "_exit":
            continue
        if v is None:
            st.pop(k, None)
        else:
            st[k] = v
    if "_exit" in changes:
        from bot.lab.exitlab import settings_for
        from bot.lab.variants import params_for
        import json as _j
        base_p = _j.loads((Path(__file__).resolve().parents[2] / "config" / "params.json").read_text())
        st.update(settings_for(changes["_exit"], params_for(base, base_p)))
    for k in ("long_check", "past_test", "retired_at", "reason", "parent", "fix"):
        s.pop(k, None)
    s.update(id=sid, status="candidate", origin="review", added=today, root=root, round=rnd,
             name=f"{base['name'].split(' · fix:')[0]} · fix: {what}",
             about=(f"Review round {rnd} of '{base['name'].split(' · fix:')[0]}' ({why}): {what}. " + base.get("about", ""))[:900])
    if by != "review":
        s["about"] = f"Idea rescuer's fix: {what}. " + s["about"]
    return s


def _new_id(today, taken):
    k = 1
    while f"RV{today[2:4]}{today[5:7]}{today[8:10]}{k:02d}" in taken:
        k += 1
    sid = f"RV{today[2:4]}{today[5:7]}{today[8:10]}{k:02d}"
    taken.add(sid)
    return sid


def _last_turn(idea):
    """When the idea last had fixes queued (or entered the review, if never)."""
    return max([f.get("queued") or "" for f in idea["fixes"]] + [idea.get("entered") or ""])


def queue(state, today, taken, sugg, fingerprints, fingerprint, active=()):
    """Today's fixes to test: the rescuer's suggestions first, then each idea's next mechanical fixes.
    active: ids of strategies trading in the lab now; an idea whose own strategy is back in the lab (restored) waits."""
    out, used = [], set(state.get("used_suggestions", []))
    taken = taken | {f["id"] for i in state["ideas"].values() for f in i["fixes"] if f.get("id")}   # never reuse an id
    waiting = {x.get("root") for x in sugg if x.get("id") not in used}
    # Order (rescuer 2026-12-12): the rescuer's fixes first (a pass of their own, so an idea's menu fixes don't crowd
    # out another idea's rescuer fixes), then the idea that has waited longest, then the fewest rounds. "Fewest rounds
    # first" alone (2026-12-11) let up to 6 new ideas a day (x5 fixes = all 30 slots) take every slot: on Dec 12 E, K,
    # L, LB and B got none and 10 rescuer fixes for them sat untested. An idea given rescuer fixes gets its menu fixes
    # in a later round.
    order = sorted(state["ideas"].items(),
                   key=lambda kv: (kv[0] not in waiting, _last_turn(kv[1]), kv[1].get("round", 0)))
    for rescuer_pass in (True, False):          # pass 1: only the rescuer's fixes, so they are tested first
        for root, idea in order:
            if idea["status"] == "reviewing" and live_only(idea["base"]):
                _live_only(idea, today)
            if idea["status"] == "reviewing" and placebo(idea["base"]):
                idea.update(status="shelved", shelved_at=today,
                            verdict="a placebo control: it exists to show what luck looks like, so there is nothing to rescue")
                continue
            if idea["status"] == "reviewing" and root in active:
                idea["verdict"] = "back in the lab (restored): no fixes while it trades"
                continue
            if idea.get("verdict", "").startswith("back in the lab"):
                idea.pop("verdict")
            if idea["status"] != "reviewing" or len(out) >= MAX_FIXES_PER_DAY:
                continue
            rnd = idea["round"]
            if any(f["round"] == rnd and f.get("result") is None for f in idea["fixes"]):
                continue                                       # this round is still waiting for its results
            mine = [x for x in sugg if x.get("root") == root and x.get("id") not in used]
            if rescuer_pass and not mine:
                continue
            todo = [(x.get("what", "rescuer's fix"), x.get("set", {}), x.get("id")) for x in mine]
            tried = {f["what"] for f in idea["fixes"]}
            if not rescuer_pass:
                todo += [(w, c, None) for w, c in menu(idea["base"], idea["why"], idea.get("best_exit")) if w not in tried]
                todo += [(w, c, None) for w, c in combos(idea) if w not in tried]      # then build on the closest ones
            n = 0
            for what, changes, sug in todo:
                if n == PER_ROUND or len(out) >= MAX_FIXES_PER_DAY:
                    break
                sid = _new_id(today, taken)
                s = make_fix(idea["base"], what, changes, root, rnd + 1, sid, today, idea["why"],
                             by="rescuer" if sug else "review")
                if fingerprint(s) in fingerprints:
                    taken.discard(sid)
                    idea["fixes"].append({"round": rnd + 1, "what": what, "id": None, "result": "already tested"})
                    continue
                fingerprints.add(fingerprint(s))
                idea["fixes"].append({"round": rnd + 1, "what": what, "id": sid, "by": "rescuer" if sug else "review",
                                      "result": None, "queued": today, "changes": changes})
                if sug:
                    used.add(sug)
                out.append(s)
                n += 1
            if n:
                idea["round"] = rnd + 1
            elif not rescuer_pass and not any(f.get("result") is None for f in idea["fixes"]):
                idea.update(status="shelved", shelved_at=today, verdict="every fix on the menu has been tried")
    state["used_suggestions"] = sorted(used)
    return out


def _live_only(idea, today):
    """Rescuer 2026-12-11: SM1-SM4 (top-trader followers) and C (looks every minute) were queued fixes the 90-day test
    never runs (it replays 5- and 15-minute looks, no trader feeds): they sat "testing", used the day's slots, and
    would have been shelved for "none passed" without one test. They are judged live instead."""
    for f in idea["fixes"]:
        if f.get("result") is None:
            f["result"] = "can't be tested on past prices"
    idea.update(status="live only", live_only_at=today,
                verdict="no past-price test can replay it (live trader feeds or 1-minute looks); only live trading can judge it")


def combos(idea, top=3):
    """Pairs of the best-scoring fixes so far, combined (a near miss plus another near miss)."""
    done = [f for f in idea["fixes"] if isinstance(f.get("result"), dict) and f.get("changes") is not None]
    done.sort(key=lambda f: -(f["result"].get("return_pct") or -999))
    out = []
    for i in range(min(top, len(done))):
        for j in range(i + 1, min(top, len(done))):
            a, b = done[i], done[j]
            if set(a["changes"]) & set(b["changes"]) - {"stop_max"}:
                continue                                   # both change the same thing: can't combine
            out.append((f"{a['what']} + {b['what']}", {**a["changes"], **b["changes"]}))
    return out


def enter(state, base, r, rand, today, reason):
    """An idea joins the review (once; a reopened one keeps its history)."""
    root = base.get("root") or base["id"]
    if root in state["ideas"] or base["id"] in ("A", "Y", "Z", "SR", "L7") or base.get("origin") == "review" \
            or placebo(base):
        return False
    e = (r or {}).get("entry_exit") or {}
    state["ideas"][root] = {"name": base["name"], "family": base.get("family"), "entered": today, "reason": reason,
                            "why": diagnose(r, rand), "gross": gross(r), "random_gross": rand, "best_exit": e.get("best_learn"),
                            "base": {k: v for k, v in base.items() if k not in ("past_test",)}, "round": 0,
                            "status": "reviewing", "fixes": [], "reopened": 0}
    if live_only(base):                          # listed, but takes no review slot: there is nothing to retest
        _live_only(state["ideas"][root], today)
        return False
    return True


def update(state, past, rand, today, trades=None):
    """Records today's quick-test results. Returns the fixes that passed (to join the lab).
    trades: the 90-day test's trades by strategy id; with them, a gated fix that passes only because it sat out a half
    must also beat random entries of its side opened the same days by GATE_EDGE a trade (same_days_edge)."""
    passed = []
    for root, idea in state["ideas"].items():
        if idea["status"] != "reviewing":
            continue
        for f in idea["fixes"]:
            if f.get("result") is None and f.get("id") not in past and f.get("queued", today) < today:
                f["result"] = "not tested (the daily run missed it)"
            if f.get("result") is None and f.get("id") in past:
                r = past[f["id"]]
                ch = {k: v for k, v in (f.get("changes") or {}).items() if k != "_exit"}
                st = {**idea["base"].get("set", {}), **ch}
                gate = gated({k: v for k, v in st.items() if v is not None})
                ok = quick_pass(r, gate)
                edge = None
                if ok and gate and trades is not None and not quick_pass(r):     # passed only by sitting out a half
                    edge = same_days_edge(trades.get(f["id"]), trades.get("SR" if st.get("side") == "short" else "Y"))
                    if edge is not None and edge < GATE_EDGE:
                        ok = False
                f["result"] = {"return_pct": r.get("return_pct"), "closed": r.get("closed"), "pf": r.get("profit_factor"),
                               "gross": gross(r), "passed": ok,
                               "halves": [r.get("first_half_pct"), r.get("second_half_pct")],
                               "half_trades": [r.get("first_half_closed"), r.get("second_half_closed")]}
                if edge is not None:
                    f["result"]["vs_random_same_days"] = round(edge, 3)
                if ok:
                    passed.append((root, f["id"]))
        done = [f for f in idea["fixes"] if isinstance(f.get("result"), dict)]
        if any(f["result"]["passed"] for f in done):
            idea.update(status="promoted", promoted_at=today,
                        verdict=f"fix '{next(f['what'] for f in done if f['result']['passed'])}' passed the quick test")
            continue
        waiting = any(f.get("result") is None for f in idea["fixes"])
        if waiting:
            continue
        gs = [f["result"]["gross"] for f in done if f["result"].get("gross") is not None]
        if idea["round"] >= 1 and rand is not None and len(gs) >= 3 and \
                all(abs(g - rand) < NO_SIGNAL for g in gs + ([idea["gross"]] if idea.get("gross") is not None else [])):
            idea.update(status="shelved", shelved_at=today,
                        verdict="no direction at all: every version moved like random entries before costs, either side, on any chart")
        elif idea["round"] >= MAX_ROUNDS + idea.get("reopened", 0):
            best = max(done, key=lambda f: f["result"].get("return_pct") or -999, default=None)
            idea.update(status="shelved", shelved_at=today,
                        verdict=f"{len(done)} fixes over {idea['round']} rounds, none passed the quick test"
                                + (f" (closest: '{best['what']}', {best['result']['return_pct']:+.1f}%)" if best else ""))
    return passed


def reopen(state, sugg, today):
    """The rescuer may reopen a shelved idea once, with a new kind of fix (a suggestion naming it)."""
    used = set(state.get("used_suggestions", []))
    for x in sugg:
        idea = state["ideas"].get(x.get("root"))
        if idea and idea["status"] == "shelved" and x.get("id") not in used and idea.get("reopened", 0) < REOPEN_MAX:
            idea.update(status="reviewing", reopened=idea.get("reopened", 0) + 1, reopened_at=today)


def write(state, folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "ideas.json").write_text(json.dumps(state, indent=1))
    ideas = state["ideas"]
    by = {k: [(r, i) for r, i in ideas.items() if i["status"] == k] for k in ("reviewing", "promoted", "shelved", "live only")}
    pc = lambda v: "—" if v is None else f"{v:+.1f}%"
    lines = ["# The idea pipeline", "",
             "Every idea that fails gets reviewed and retested before it is given up on (Brandon, 2026-12-10; "
             "bot/lab/pipeline.py). Fixes are set before testing and run in the next daily 90-day test (the quick "
             f"test: {QUICK['closed']}+ trades, profit factor {QUICK['profit_factor']}+, money made in both halves). A fix "
             "that passes joins the lab and goes on to the 2-year check, the deep check since 2020 and live paper "
             f"trading. Enough is enough: shelved after {MAX_ROUNDS} rounds of up to {PER_ROUND} fixes with none passing, "
             "or at once when no version shows any direction before costs. The idea rescuer (AI agent) adds its own "
             "fixes through lab/pipeline/suggestions.json and can reopen a shelved idea once.", "",
             f"Reviewing {len(by['reviewing'])} · promoted {len(by['promoted'])} · shelved {len(by['shelved'])}"
             f" · live only {len(by['live only'])}", ""]
    for k, title in (("reviewing", "Being reviewed"), ("promoted", "Passed the quick test (on to the 2-year check)"),
                     ("shelved", "Shelved (enough is enough)"),
                     ("live only", "Live only (no past-price test can replay it; judged by live trading)")):
        lines += [f"## {title}", "", "| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |",
                  "|---|---|---|---|---|"]
        for root, i in sorted(by[k], key=lambda x: x[1].get("entered", ""), reverse=True)[:60]:
            tried = "; ".join(f"{f['what']} ({pc(f['result']['return_pct']) if isinstance(f.get('result'), dict) else f.get('result') or 'testing'})"
                              for f in i["fixes"])[:600] or "—"
            lines.append(f"| {root}. {i['name'][:60]} | {i['why']} | {i['round']} | {tried} | {i.get('verdict', '')} |")
        lines.append("")
    (folder / "README.md").write_text("\n".join(lines))
