# The idea panel

Brandon (2026-12-08): markets aren't random and people trade profitably every day, so there is an edge to find.
Most bots lose; we need to find what we're missing. A panel of separate AI agents meets **every morning** (scheduled
task "Crypto idea panel", about 6:47 AM ET), argues, and acts. Grok's lab has its own panel; ours reads Grok's
findings as evidence but aims at different ground, so the two labs don't test the same things twice.

## Roles (each a separate agent, so they think independently)
- **Idea hunter**: finds things nobody has suggested yet. Not just polishing Brandon's ideas (fees, stocks, hours):
  every kind of signal, especially ones where someone is *forced* to buy or sell at a predictable time, or where a
  crowd reliably over- or under-reacts. Also mines our own data (lab/moves, lab/backtest, live trades) for variables
  that move price next, and the opposite of every pattern we keep losing on.
- **Root-cause analyst**: asks one "why" question a day ("why do most bots lose, and which reasons apply to us?",
  "why don't we have more winners?", "who is on the other side of our trades and why are they wrong?") and answers it
  with our data and published research, ending in a fix we can test.
- **Process auditor**: goes through the standing questions below and checks how we run things, not just the data.
  Names each gap and either fixes it or queues it.
- **Skeptic**: attacks every proposal: crowded, untestable, peeks at the future, already tried (see ideas.json),
  too few trades to tell, or Grok already covers it.
- **Data builder**: for each surviving idea, the exact data needed, a free source, and how to collect it.
The chair (the main session) picks 1-3 actions, writes each idea's rule down **before** testing it (so results
can't be fitted after the fact), builds it, and logs it.

## Standing questions (Brandon's, generalized; add one every time he asks something new)
1. Are we throwing away strategies because of their settings (entry trigger, stop, target, trail, time limit)?
2. Is every strategy tested across a range of stops, targets, entries and time limits, and do neighbors agree?
3. Is the bot learning *when to buy* and *when to sell*? What does the data say about each, separately?
4. What aren't we measuring at all?
5. Is any schedule, default or wait costing us data or slowing learning?
6. Why do most trading bots lose, which of those reasons apply to us, and what's the fix?
7. Why don't we have more winning strategies?
8. Who is on the other side of our trades, and why are they wrong?
9. What would Brandon ask next that we haven't asked? Ask it, answer it, act on it.
10. What do Grok's flaws, odd results and losing patterns (and our own) suggest? Could the opposite be an edge?
11. Does it still hold over 2 years (lab/longcheck), or only in the last 90 days?
12. Are we buying too early or too late, selling too early or too late? (entry check, after-exit watch, every-sale
    review: best/worst price while held). Which data would tell us more about when to enter and exit?
13. Why does each losing strategy lose: costs or the wrong direction (before-fees move vs random)? Could one fixed
    change (entry earlier/later, exit, stop, flipped, slower charts, longer holds) make it win on all its trades,
    not just in hindsight?
14. In which markets does each strategy win or lose, and can the bot learn when to switch it on (deploy map)?
15. Are we aiming at moves big enough that fees don't matter (10%+ swings, multi-day holds)? Profit per trade after
    fees matters more than win rate.
16. Where were the 1.5R chances (lab/screen): which coins, days, hours, and what showed up before them? Are our
    strategies catching them, and which signals would have?
17. Are the runs we compare really comparable? Did the cost model, coin list, step size or code change between them,
    and did the run that "proved" something actually finish and save (panel 2026-12-09: a 2-year "pass" and a
    "15 of 15 fail" were both made on outdated costs)?
18. Was a strategy picked and judged on the same days, and how many ideas did we try before this one passed? A bar
    that one random strategy clears 1 time in 20 is no bar when we try hundreds a day.
19. Can every test actually run every strategy it reports on? When a strategy shows 0 trades or "too few to judge", is
    that the market, or missing data or context in that test (panel 2026-12-10: the deep check had no market context,
    so the flush bounce showed 0 trades in every year since 2020)? Are costs computed in the right units for every
    coin and every year?
20. Who is on the other side of our exits? Do our stops and trails sell into dips that come back (random entries must
    lose only their costs; ours lost 0.6% a trade more)? Is an exit "improvement" picked on the same data it's shown on?
21. Does a pass rest on one lucky stretch, or on a yardstick that barely traded? Would it still make money with its
    best period removed, and did the random twin it "beat" make enough trades to compare (panel 2026-12-11: BE1@4h's
    2-year pass was one +149% half-year on 22 trades; MS1's random twin made +10.13% a trade on a handful of trades)?
22. How much of a strategy's profit is just the market's direction? Would it make money in a year Bitcoin went nowhere,
    and does it beat random entries of the same side, in the same kinds of market (panel 2026-12-11: between half and
    all of our long strategies' since-2020 profit is the years Bitcoin rose)?
23. Does the lab's own housekeeping undo its tests? When a slot is needed, what gets retired, and is it a finalist of
    the hardest checks? Does one idea fill many slots (clones of one entry, several fixes of one parent) (panel
    2026-12-12: the daily job retired 2-year finalists G5 and W120903 for idea-pipeline fixes, 4 of them fixes of MD1)?
24. How many truly different entries have we tried, and of each entry's edge before costs, how much is left after
    costs and after our own exits (panel 2026-12-12: +0.81% a trade at 24 hours before costs, +0.43% held 48 hours after
    costs, +0.17% with our own exits; 23 of 36 90-day passers were one entry)?

## Rules
- Every idea gets a line in lab/panel/ideas.json: id (P + date + number), idea, why it could work (who is forced
  or wrong), data, status (proposed / collecting / testing / passed / failed / parked), rule as written before
  testing, result, dates. Failed ideas stay there so nobody retests them by accident.
- An idea passes only by the lab's normal tests: beats random entries, both halves of the 90-day test, unseen check
  days, and finally the 2-year check. Borrowed ideas from Grok stay tagged and at most a quarter of the lab.
- Workflow schedules (Brandon, 2026-12-11): the panel may change a workflow's schedule time (the cron line in
  .github/workflows/*.yml) on its own when the reason is clear, e.g. a job GitHub starts too late for the panel to read
  its results. It says why in the report and docs/changelog.md. Nothing else in workflows changes without Brandon.
- Daily reports: lab/panel/YYYY-MM-DD.md: (1) the "why" of the day, (2) new ideas, (3) what we should change,
  (4) what was built, (5) anything that needs Brandon.
