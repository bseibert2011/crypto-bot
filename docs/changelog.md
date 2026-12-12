# Settings changelog

- 2026-12-07: starting settings (see config/params.json).
- 2026-12-07: added an always-on server runner (bot/live.py, deploy/setup.sh). It runs a cycle 30 seconds after
  each 15-minute bar closes and checks stops every minute, selling at the bid when price hits the stop. While it
  runs (state/live.json less than 40 minutes old), the GitHub run stands aside; otherwise GitHub takes over.
  Strategy settings unchanged. Still paper money.
- 2026-12-07: added a live, read-only dashboard served by the droplet on port 8080 (bot/dashboard.py,
  dashboard/index.html): live price candles with buys, sells, entry and stop lines, open trades, balance over time,
  trade history and the market view. Strategy settings unchanged.
- 2026-12-07: dashboard: the chart price now ticks every 2 seconds and starts a new candle on time; added a 1-minute
  view and fixed the 5-minute view (it returned a server error); "Open trades" now reads "1 open, room for 1 more
  (max 2)". Needs the dashboard service restarted to pick up. Strategy settings unchanged.
- 2026-12-07: the server now checks stops every 5 seconds instead of every minute (bot/live.py), so a crash is sold
  faster. Strategy settings unchanged.
- 2026-12-07: added the strategy lab (docs/lab.md): a past-price test of 10 strategies on GitHub (Sundays and on
  demand) and a live lab on the server where 11 strategies trade play money side by side, shown on the dashboard.
  The contest bot is unchanged; a lab winner only takes over with Brandon's OK.
- 2026-12-07: the lab now runs itself (Brandon's OK): a daily job tests 30 new strategy ideas on 90 days of prices,
  adds winners and retires losers (rules in docs/lab.md). Added L (Bitcoin-trend filter), M (big breakouts),
  N (volume spike, tight exits). Dashboard shows every lab trade live and what the lab changed. Contest bot unchanged.
- 2026-12-07: the lab and dashboard services restart themselves when new code arrives from GitHub (bot/selfupdate.py),
  so lab updates no longer need setup.sh re-run. The contest bot still only updates through setup.sh.
- 2026-12-07: looser lab guardrails (Brandon: room for big losses and big wins): lab strategies trade down to $100
  and pause only after a 25% day; new ideas vary bet size and trades at once; up to 2 live trials a day; only a 50%
  live loss retires a strategy on its own. Fixed: a trial now goes to the best idea with enough trades, not only the
  single best. Contest bot unchanged.
- 2026-12-07: every sale is now watched for 24 hours to judge the exit (sold too early / good exit / about right;
  bot/afterexit.py) for the contest bot, the live lab and the past-price test. The daily lab job uses it to test
  looser- or tighter-exit versions of its best strategies. Shown on the dashboard. Contest bot trading unchanged
  (it only records the check).
- 2026-12-07: the contest bot's server runner also restarts itself on new code, right after a cycle, without an extra
  off-schedule cycle. Takes effect after one more setup.sh run.
- 2026-12-07: fixed: a second lab run on the same day re-added the same strategy under a new id (S120721 = S120720);
  exact copies are now skipped and S120721 is retired.
- 2026-12-07: switched the contest bot, live lab, past-price test and dashboard to Coinbase prices (Brandon's choice:
  Coinbase prices, Alpaca's fees). Why: Alpaca's own data only covers its small exchange; in the data check most
  coins had zero volume in 140-190 of 191 fifteen-minute candles, and one TRUMP candle was 78% off
  (lab/data-check.md). The coin list is now coins Alpaca can trade that Coinbase also lists (all 32). The live lab
  started over on the new prices (old books archived on the server). Fees unchanged (0.25%).
- 2026-12-07: lab built for many more trades: 10 new hand-made strategies (O-Z: fast/loose, momentum, bounce, any-trend,
  and two random-entry controls), new entry ideas momentum and drop_bounce, up to 40 strategies, 40 new ideas a day
  with up to 4 live trials. Contest bot unchanged.
- 2026-12-07: lab can test limit-order buying (0.15% fee, no slippage, may not fill); added LA-L7, limit versions of the
  contest rules, the three near-break-even ideas and the random control. The daily job now tries limit buys in 40% of
  new ideas. Contest bot unchanged.
- 2026-12-08: every buy now gets a 4-hour timing check (good timing / bought late / could have waited / flat;
  bot/entrycheck.py) in the contest bot, live lab and past-price test; the daily job tests patient-buy and quick-buy
  versions of its best strategies from it. New daily big-move study (bot/lab/moves.py): which early signs come
  before 4%+ jumps, found on 60 days and confirmed on 30 unseen days; confirmed signs become early_signs strategies.
  Both shown on the dashboard. Contest bot trading unchanged (it only records the checks).
- 2026-12-08: top-trader tracking on Hyperliquid (bot/smartmoney.py, bot/lab/smart.py): up to 40 consistent winners
  picked daily, their trades on our coins recorded live and studied (their timing, exits, hold times, them vs our bot).
  Lab strategies SM1-SM4 follow them (live only). Lab limit raised to 50 strategies. Contest bot unchanged.
- 2026-12-08: lab can short (1x futures model: 0.05% fees, funding, upside-down signals and exits; bot/lab/shorts.py).
  Added shorts SA-SR (incl. random control and follow top traders' shorts), longs at futures fees PF1-PF3, a daily
  study of what comes before drops, and 35% shorts among the daily job's new ideas. Lab limit 60. Contest bot unchanged.
- 2026-12-08: fixed: the drops study described its signs in upside-down price terms; now real prices.
- 2026-12-08: trading hours in the lab (bot/lab/sessions.py): per-session results per strategy, learned-hours
  versions kept only if they beat all-day trading on the unseen last 30 days; shown on the dashboard. Contest bot unchanged.
- 2026-12-08: stress test in the 90-day results (1,000 redraws of each strategy's trades; bot/lab/montecarlo.py),
  shown on the dashboard; top-trader tracking limited to our coins. Contest bot unchanged.
- 2026-12-08: market context (docs/lab.md "Market context"): the lab now tracks funding, open interest, Fear & Greed,
  daily trends, coin strength and market mood; the big-move study checks them; added 10 lab strategies using them
  (TD1-2 daily trend, ST1-2 strongest coins, CF1-2 crowded bets, FG1-2 fear/greed, MD1-2 market mood). Lab cap
  raised to 75. Dashboard: new Market context card. Contest bot unchanged.
- 2026-12-08: shared data with Grok's lab (docs/grok-findings.md, raw data in research/grok/2026-12-08). Added 4
  borrowed ideas, tagged "idea from Grok" (G1-G4): the 8% drop bounce with a fixed 2.5x-risk target (Grok's only
  3-year-robust result) at futures and Alpaca fees, and Grok's fixed-target exit on MD2 and PF1. New lab setting
  take_profit_r. Lab cap 80. Contest bot unchanged.
- 2026-12-08: the lab tracks the stock market (S&P 500, Nasdaq, Dow, small caps, VIX, dollar, 10-year yield,
  Coinbase/MicroStrategy/IBIT stocks; docs/lab.md). The big-move study tests them as early signs; new family
  stocks_follow and strategies SK1-SK3; dashboard Market context card shows them. Lab cap 90. Contest bot unchanged.
- 2026-12-08: entries and exits judged separately (bot/lab/exitlab.py): entry quality vs random entries, and a menu
  of 9 exits replayed on every entry's real price path, learn 60 / check 30 days. The daily job now also tries
  "best exit" versions (X ids) when an exit wins on unseen days too. Contest bot unchanged.
- 2026-12-08: exit menu now also tries stops 1.5x and 2x as wide; daily settings sweep of the 3 best strategies
  (neighbors must mostly win too); the 2-year check (bot/lab/longcheck.py, weekly) and it's now required before any
  contest switch. Contest bot unchanged.
- 2026-12-08: the idea panel (docs/panel.md): separate agents (idea hunter, root-cause analyst, process auditor,
  skeptic, data builder) meet every morning, log ideas in lab/panel/ideas.json and build the best 1-3.
- 2026-12-08: 2-year check fixed: each 6-month period now starts fresh with $500 (the vault/floor rules ended
  strategies for good after one bad stretch, hiding later markets). Daily job's save step re-applies its decisions
  on top of the newest files (bot/lab/merge.py), so changes by other jobs no longer make it lose a day's results.
- 2026-12-08: the lab costs every strategy (except A) as a Coinbase US perpetual-style futures trade and trades only
  coins with a Coinbase perp contract (bot/lab/venue.py); the lab also watches those coins. Brandon: real money would
  use Coinbase, not Alpaca; shorting stays on the table. Coinbase US spot (0.9% per market order) isn't viable.
- 2026-12-08: every sale reviewed against the best and worst price while held (bot/lab/review.py): kept vs best,
  sold too late (gave back over half of a 1R+ gain), losers that were up first, winners that dipped first, hours to
  the best price. In lab/backtest/README.md and on each lab sale on the dashboard.
- 2026-12-08: Brandon's "why do we lose / can losers be fixed" questions: the daily report shows each strategy's move
  before fees vs random entries; strategies that clearly pick the wrong side get a flipped version (F ids); a deploy
  map tries one market condition at a time per strategy, learned on 60 days, kept only if it wins on the unseen 30
  (W ids); a second big-move study looks at 10%+ swings within a day (lab/moves/big, big-drops; B/K ids with wide
  stops and 3x targets). Exit tests run faster.
- 2026-12-08: the lab's tests run on all 4 processors of GitHub's computers at once (same results, about 3-4x faster).
- 2026-12-08: fixed the Coinbase futures list: it had picked up Coinbase's international perps ("-INTX", not open to
  US residents: 131 contracts, so the lab watched 140 coins and the daily job took 90 minutes). Now only US
  perpetual-style contracts ("-CDE"), and the lab watches the contest coins plus the 12 busiest US contracts. Price
  and funding history are saved between runs, so only new data is downloaded.
- 2026-12-08: the opportunity screen (bot/lab/screen.py, lab/screen/README.md; Brandon's idea): every coin, every day,
  was there a chance at +1.5R (1.5x the distance to the stop) before the stop within 24 h? And within a week, with a
  wider stop? Plus what came before those chances (learn 60 / check 30 days); confirmed signs become strategies that
  sell at +1.5R (O/Q daily, V/U weekly).
- 2026-12-08: open-interest history from Coinalyze (Brandon's account; key as the COINALYZE_API_KEY GitHub secret,
  bot/lab/oi.py): 2-hour and 24-hour open-interest changes per coin (Binance USDT perps), saved daily so our history
  keeps growing; the big-move study and the opportunity screen now test them. Live: the same numbers from Hyperliquid.
  Liquidations stay Grok's area.
- 2026-12-09: idea panel (lab/panel/2026-12-09.md). The 2-year check works again: it had stopped saving, and the
  last saved result used the wrong costs. The corrected run (in the job's log) shows no strategy holds up over 2
  years, X120804 included, so ideas.json now says so. Stricter add rules: live trials must make money; versions
  learned from the same 90 days must also win the unseen last 30 days. New test idea: US-close fade (UC1-UC6, with
  placebo hours, rule written down first). The big-move study now also tests weekday, day of month, days to month
  end and New York hour. Random daily-trend ideas hold for days again. Retired 4 exact copies (PF1, PF2, G2, SK2)
  and 2 clear losers (J, P).
- 2026-12-09: 2-year check: over the 3 periods that don't overlap the 90-day test, a strategy must also make money on average (Claude's call; Brandon left it to Claude).
- 2026-12-09: fairer 2-year check (Brandon): periods a strategy sat out (under 5 trades, e.g. a down-market-only
  strategy) don't count against it; under 50 trades over 2 years = "too few trades to judge yet", not a fail. Before
  a strategy is given up on, the check says why it fails (wrong side, no edge before costs, entries no better than
  random, exits giving it back, which market it wins in) and tries one fix chosen on the first year (market filter,
  exit, entry timing or flip); a fix that also makes money in the second year rescues it into the lab (RS ids).
  Daily retirements now record why too.
- 2026-12-09: lab account like a real futures account (Brandon: the $500 is the contest's): lab strategies start with
  $10,000 (floor $2,000) and trade whole Coinbase contracts only; A keeps the contest's $500. The live lab archived its
  $500 books (lab/live/archive-account500-...) and started fresh.
- 2026-12-09: fix: returns are measured against each strategy's own account ($10,000 lab, $500 A), in the past test and the live lab.
- 2026-12-09: big-firm scorecard (Brandon's Perplexity checklist; bot/lab/scorecard.py): the daily past-price test now
  reports Sharpe and Sortino after costs, a per-trade t-stat, a deflated Sharpe ("real after luck", correcting for how
  many strategies were tested), beta/alpha against Bitcoin, % of profitable days and weeks, worst day and week, and the
  longest time below a peak. Added to the contest-switch rules in docs/lab.md. Fixed: lab returns are measured against
  each strategy's own account size ($10,000 lab, $500 contest). Contest bot unchanged.
- 2026-12-09: contest bot floor rule (Brandon's yes): the $250 floor now counts the vault (total value), re-checked every
  cycle. Before, it counted trading money only, so banking half of each win could stop the bot for good while it was
  still ahead (Grok found and fixed the same problem in its bot today). Applies to strategy A in the lab too. Strategy
  settings unchanged.
- 2026-12-09: chart sizes (Brandon: a strategy may only work on 15-minute, 1-hour or 4-hour candles, but on many coins).
  New lab setting "chart" (15/60/240): the signal, stop size and trailing stop are measured on that chart's candles
  (stops still checked on the fine candles). The 2-year check now runs every checked strategy on all three chart sizes,
  each judged on its own, and shows how many coins each made money on. About 3 in 10 new random ideas now use 1-hour or
  4-hour charts. The 2-year check also re-runs every winner next to random-entry and other-hour twins with the same
  exit, to tell a real entry edge from riding the market. Contest bot unchanged.
- 2026-12-09: Claude review. New entry idea "flush bounce" (buy the first up candle after a 15%+ fall over 3 days,
  hold for days with a fixed target; from Grok's 3-year flush study, written as our own rule): G5. New lab setting
  "breakeven stop" (stop moves to the buy price once a trade is up 1x its risk): BE1, a twin of S120734, the only
  strategy that holds up over 2 years. The 2-year check's two rescues (7% drop bounce and an 11 AM short, both with a
  3x target) were stuck outside the full lab; rescues now make room, and making room never retires the random
  controls. Retired 6 clear losers (SK1, S120825, FG1, G, W, SE: -18% to -42% in 90 days). Contest bot unchanged.
- 2026-12-09: raw signal test (Brandon: don't let our own rules hide a winner). The daily 90-day test now scores every
  signal a strategy gives on its own, with its own exits and real costs but without the account rules (trades at once,
  bet size, floor, pauses), next to random signals. A "hidden winner" (signals win, its normal run lost) gets a version
  with more room to take them (MR ids). Shown in lab/backtest/README.md and on the dashboard. Contest bot unchanged.
- 2026-12-09 (evening): first 2-year results on all chart sizes. Average per 6 months: 15-minute charts -12.4% (2 of 22
  strategies profitable), 1-hour -5.9% (3 of 10), 4-hour +2.4% (4 of 10). Entry beats random entries with the same exit:
  UC4 with the rescue exit (+0.96% a trade, 3 of 4 periods, only 1 of 5 other hours also works, not riding Bitcoin) and
  Grok's flush bounce on 4-hour candles (+3.32% a trade, 4 of 4 periods). Chart versions that hold up with a real entry
  now join the lab like rescues. Fixed: two 2-year runs finishing close together collided when saving.
- 2026-12-09 (night): deep check (bot/lab/deepcheck.py, weekly after the 2-year check): finalists replayed year by year
  since 2020, next to random entries with the same exit. Grok's 6-year test showed the 11 AM short lost badly in
  2020-2024 although it won every period of our 2 years; the deep check is our own test of that, and "lasts since 2020"
  is now a contest-switch condition.
- 2026-12-09 (night, from Brandon's outside-AI checklist): the lab now reports every strategy's results in bull, bear
  and sideways markets (bot/lab/regime.py, from Bitcoin's 200-day average and 30-day change known before each day) in
  the 2-year and deep checks, and re-runs every finalist with trading costs doubled. Both are now contest-switch
  conditions. Risk-per-trade and drawdown-stop items are for the real-money rules, not the lab. Contest bot unchanged.
- 2026-12-10: idea panel (lab/panel/2026-12-10.md). Why of the day: our entries are right slowly, our exits wrong
  fast: over 2 years strategies move +0.47% a trade their way after 24 h before costs but make -0.71% with their own
  exits (about 0.78% lost to exits, 0.40% to costs); random entries lose 0.6% a trade beyond costs. Built: the deep check
  now has market context since 2020 (it had none, so the flush bounce never traded) and checks every strategy that holds
  up; futures costs in the right units (PEPE was charged ~1.1% a side, old years as if contracts were tiny); a pre-set
  slow exit (hold 48 h, fixed 8% stop) on every entry in the 2-year check, with random shorts as a control; finished
  S&P bars only in the live lab; controls SR and L7 can't be retired (L7 back, ST1 retired). Contest bot unchanged.
- 2026-12-10: deep check results. The 11 AM short lost in 2020-2024 every year and only won 2025-26 (agrees with
  Grok): not an edge. Grok's crash bounce on 4-hour candles made money in 4 of 7 years and beat random entries in 5,
  winning in bull (+6.2% a trade) and sideways (+3.5%) markets and losing in bear ones (-1.4%). Added G6 (the same,
  skipping clear Bitcoin downtrends) as a forward-only paper test; retired SB (worst active, -29.8%).
- 2026-12-10 (Brandon: change the workflows if needed): the 2-year check reruns on any lab-code change (not just its
  own file), the deep check starts when the 2-year check finishes (it used to start at the same time and read the
  previous results), and the data-quality check runs daily (stale since Dec 8). Contest bot workflow unchanged.
- 2026-12-10 (afternoon): first slow-exit (H48) results: random entries held 48 h lose 0.57% a trade (rule (a) line
  0.55%: failed narrowly); H48 beats the own exits for 11 of 19 entries (rule (b) needed 2/3: failed), helping buys
  (+0.34% a trade) but not shorts; 4 entries beat random in all 4 periods with H48 (W120901, BE1, S120708 and the 11 AM
  placebo UC4) and now go to the deep check. With the cost fix random longs lose 0.55% a trade with normal exits (was 1.03%).
- 2026-12-10: support/resistance and double/triple bottoms (Brandon). New lab family "levels" (bot/lab/signals.py):
  double/triple bottom bounce, neckline break, resistance break on volume, breakout retest, support bounce; levels from
  swing lows/highs in finished candles only; as shorts the same rules upside down (tops, support breaks). Added LV1-LV10
  (5 patterns, long and short, 1-hour and 4-hour charts), all marked for the 2-year check; about 1 in 7 new random ideas
  is now a level idea with varied settings. Retired the 10 weakest active strategies to make room.
- 2026-12-10 (afternoon): where is the real line? (Brandon). Level strategies can draw their line on a bigger chart
  (lvl_chart: 4-hour or daily) than the one they trade on; the daily sweep now moves the line (touch distance, swing
  width, history) and new level ideas sometimes draw it on the 4-hour or daily chart. New study bot/lab/levelgrid.py
  (lab-levelgrid.yml): 6 patterns x line on 1-hour/4-hour/daily x touch within 0.5/1/2% x long/short = 108 ways over 2
  years, next to random entries with the same exits. Fixed: shorts didn't flip the bigger chart. Tests no longer
  depend on strategies B and C, which the daily job retired today.
- 2026-12-10 (evening): the idea pipeline (Brandon: "every time an idea doesn't work, an agent looks it over and we
  retest it; you make the rule for when enough is enough"). bot/lab/pipeline.py in the daily job: failures are
  diagnosed and get up to 5 fixes a round, quick-tested on 90 days; passing fixes join the lab marked for the 2-year
  check; shelved after 3 rounds or at once when nothing shows direction. The idea rescuer agent (docs/rescuer.md)
  adds its own fixes via lab/pipeline/suggestions.json.
- 2026-12-10 (night): level grid results (108 ways, 2 years). Buying at support (double/triple bottoms, support bounce,
  breakout retest) lost in every way the line was drawn and did worse than random entries with the same exits. The one
  signal: buying a resistance break when the line is drawn on the 4-hour or daily chart beat random entries in all 6
  of those ways (best +7.8% per 6 months; random -16%); lines on the 1-hour chart did not. Added LV11/LV12 for the
  2-year edge check and deep check; retired LV1/LV9.
- 2026-12-10 (night): market specialists (Brandon: a strategy that only works in one kind of market should be deployed
  in that market and switched off in others). Judged by the market's state on each trade's own day across 2020-2026,
  the 4-hour momentum strategy (+1.05% a trade in rising markets, -0.88% in falling ones) and the volume-spike strategy
  (+1.13% vs -0.31%) are rising-market specialists; the 11 AM short is not a falling-market specialist (it lost in
  falling markets too, incl. 2022). Added MS1/MS2 (rising markets only) and MS3 (rising and flat markets), flagged for
  the 2-year and deep checks; the deep check now also runs strategies flagged deep_check. Retired D120801/D120802 and
  one more weak strategy. New lab setting "states" (bot/lab/regime.py): trade only in the named market states, the
  same measure the deep check judges by, in every test and in the live lab.
- 2026-12-10 (night): "what changed in 2025-26?" study (bot/lab/whychanged.py, lab-whychanged.yml, on demand): the
  market itself year by year since 2020 - typical hourly move, what happens after a 1% rise by hour of day, whether
  moves continue or reverse, the 10-11 AM hour before and after the US spot Bitcoin funds, weekdays vs weekends.
- 2026-12-10 (night): fixed: Coinbase's stock-index contracts (US 500, tech, AI, defense, China; ids ending -CDE) took
  5 of the lab's extra coin slots and then dropped out for lack of price history. They're skipped now; BNB joins.
- 2026-12-11 (idea panel): honest verdicts. (1) A strategy that holds up over 2 years must still make money with its
  best period removed: BE1@4h (one +149% half-year), MS1, W121002 and BE1 no longer hold up; RS121004, LV11 and G5@4h
  still do; RS121103 (BE1@4h) retired, MS3~exit dropped from the rescue list. (2) "chosen_on": years and periods a
  strategy was picked on don't count for it; MS1-MS3 and G6 (filters chosen from the deep check's 2020-2026 results)
  become forward tests only. (3) Random twins now trade at the rate the engine really looks (15-minute steps, coins with
  a perpetual, market states); their trade counts are shown and under 20 trades a period/year isn't judged. (4) Last
  run's finalists stay in the 2-year check. (5) Live-only strategies (top-trader followers) get 14 days before they can
  be retired to make room. Two new standing questions (21, 22). Report: lab/panel/2026-12-11.md.
- 2026-12-11 (idea rescuer): pipeline and exit-check fixes. (1) Ideas no past-price test can replay (top-trader
  followers SM1-SM4, the 1-minute C) are listed as "live only" instead of queuing fixes that never run (11 of the day's
  30 slots, and they'd have been shelved untested). (2) Fix ids are never reused (a second same-day run gave SM1's
  fixes C's ids). (3) Quick test: a fix with a market-state gate set before testing may sit out a half (under 5 closed
  trades, no more than -1%), like the 2-year check; the traded half must still make money. Every "only in an uptrend"
  fix (+20-37%) had failed for sitting out the falling second half; expect them to fail the 2-year check like MD1.
  The 90-day test now counts closed trades per half. (4) Ideas with the fewest rounds get test slots first.
  (5) Exits of shorts are judged too (on upside-down prices): 42% of the 90-day test's closed trades are short
  buy-backs and none had an exit verdict, so learned exits never acted on a short. Report: lab/pipeline/audit/2026-12-11.md.
- 2026-12-11: "lab daily" now runs at 07:47 UTC (about 2:45 AM Eastern) instead of 10:17 UTC (Brandon's OK). GitHub
  started the 10:17 run at 11:50 today, after the idea panel began, so the panel read the previous day's test.
- 2026-12-11: lab ids are no longer reused the same day. Before, an idea that didn't join the lab freed its id and a later
  run that day gave it to a different rule (28 ids in a day, found by Grok's lab audit), so a row in the 90-day test could
  change rules between runs. The test now keeps the day's tested ids in lab/backtest/results.json ("ids_today") and new
  ideas skip them. Lab strategies never had this problem (0 of 156 changed rules). No strategy or setting changed.
- 2026-12-11: support and resistance by Brandon's rules (docs/sr-rules.md): pivots with N candles each side, zones of
  0.5 x ATR with 2+ touches ranked by touches/volume/recency/closing holds, role reversal after 2 closes beyond, round
  numbers, log-scale trend lines no close goes through. New lab family "sr" (bot/lab/sr.py); bot/lab/srgrid.py tests
  60 ways over 2 years (5 entries x lines on 1-hour/4-hour/daily x 2+/3+ touches x long/short) next to random entries,
  and lab/srgrid/levels-now.md lists today's lines for BTC/ETH/SOL with every pivot (date and price).
- 2026-12-11 (afternoon): Brandon's support/resistance rules, 2-year grid: bounces (support zone, uptrend line,
  retest) lost in every way, long and short; the only steady result again is buying a break of a resistance zone drawn
  on the daily chart (+7.1% per 6 months with 2+ touches, +2.7% with 3+; random entries -16%). Added SR1/SR2 for the
  2-year edge check and deep check; retired the two weakest LV strategies. Fixed: a zone that flipped (role reversal)
  stayed flipped when the price crossed back; zones now flip back and forth. Grid re-running with the fix.
- 2026-12-11 (Claude review): the 90-day leaders (23 of 90 lab strategies are versions of one short, "S&P 500 up in the
  last hour") all fail the 2-year check: they made money only in the latest two half-years, when crypto fell (random
  shorts also made +21.6% in the 90-day test's second half). Over long history the real entry edges are momentum/volume
  spikes on bigger charts (beat random entries in 6-7 of 7 years since 2020, but only make money in rising markets) and
  big flush bounces. New entry families: capitulation (selling climax: a 10%+ fall in hours ending on 3x volume, then the
  first up candle; held up to 24 hours) and btc_lead (buy a coin that hasn't yet followed Bitcoin's jump; Grok's
  "Bitcoin leads alts"). Added CP1, CP2 (selling climax on 15-minute and 1-hour candles) and G7 (Bitcoin leads); retired
  LV2, LV6, LV7, LV8, LV10 (level shorts and 1-hour resistance breaks: -10% to -25% per 6 months over 2 years). Some
  new flush-bounce ideas now sell within 24 hours (Grok: the bounce is given back between 24 and 48 hours).
- 2026-12-11 (evening): S/R grid re-run with the role-reversal fix: still nothing works broadly; the daily-chart
  resistance-zone break dropped from +7.1% to +1.9% per 6 months (2+ touches; -20.7, -2.6, +21.8, +9.0) and +1.2% (3+
  touches; 3 of 4 periods up). SR1/SR2 descriptions updated; they stay for the edge and deep checks.
- 2026-12-11: Brandon: the idea panel may change workflow schedule times on its own when the reason is clear (logged in
  its report and here); nothing else in workflows changes without him (docs/panel.md, Rules).
- 2026-12-12 (idea panel): why don't we have more winners? 42% of 2-year failures had no edge before costs, 17% were
  just the market's direction; 23 of 36 90-day passers were one entry. Fixes: 2-year finalists can no longer be retired
  to make room (the daily job had retired G5 and W120903 for 90-day fixes; both restored), one idea-pipeline join per
  parent a day (retired 3 of 4 MD1 fixes), rescues picked on period 1 and judged on unseen periods only (chosen_on
  backfilled on 13 RS strategies), "beats random" skips seen periods, random twins trade at the strategy's rate under
  "when"/mood gates, and Bitcoin-hedged results (P12100102 shorts, P12120101 momentum longs). New standing questions 23-24.
- 2026-12-12 (idea rescuer): market-context review. The 90-day window is one rising half and one falling half, so most
  results are the market's direction: 19 of the 37 fixes that passed the quick test did so by sitting out the half that
  went against them. Of the 13 we could check, 6 (every MD2 and G3 fix) made no more per trade than random shorts opened
  the same days. Fixed (bot/lab/pipeline.py): such a pass must now beat random entries of its side on the same days by
  0.3% a trade. Also fixed: new ideas took all 30 daily test slots (E, K, L, LB, B and 10 rescuer fixes got none), so
  the rescuer's fixes now get a pass of their own and then the longest-waiting idea goes first; placebo controls
  (UC5/UC6) are shelved instead of rescued; G5 (restored) gets no fixes while it trades. 15 new rescuer fixes use
  context the lab collects as an on/off switch, set before testing: coin's weekly rank, coin vs its 50-day average and
  Fear & Greed (never used as a switch before), funding, and the Bitcoin ETF's day. New panel idea P12120108 (options fear, free Deribit data).
