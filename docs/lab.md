# Strategy lab

Why: the contest bot makes about one trade a day, so it would take a month to learn anything. The lab tests many
strategies at once so we get hundreds of trades' worth of evidence in days instead of months.

Approved by Brandon in chat, 2026-12-07: build the lab; a lab winner only replaces the contest bot's strategy
**after Brandon says yes**.

Brandon, 2026-12-07: the lab should always be running and testing new strategies until we find ones that work;
Claude may add and remove lab strategies on its own judgment. Switching the **contest bot** still needs his yes.

## How it runs

1. **Live lab** (`bot/lab/live.py`, server service `claude-crypto-bot-lab`). Every active strategy in
   `lab/strategies.json` trades its own play money on live prices ($10,000 for lab strategies since 2026-12-09, like a Coinbase futures account; A keeps the contest's $500): looks for buys every 1, 5 or 15 minutes,
   checks stops every 10 seconds. It reloads the strategy file every minute (the server pulls it from GitHub every
   15 minutes), so added strategies start with a fresh account and retired ones stop and keep their final score.
   Runs apart from the contest bot, so it can't touch its trades.
2. **Daily lab job** (`bot/lab/manage.py`, GitHub workflow "lab daily", about 2:45 AM Eastern and whenever lab code
   changes). Makes 30 new random strategies, replays 90 days of real prices through them and every active one,
   then adds and retires strategies by the rules below. Writes `lab/strategies.json`, `lab/changes.json` (what
   changed and why) and `lab/backtest/` (today's test).
3. **Dashboard.** Leaderboard, a live feed of every lab trade, the change log, retired strategies, and clicking a
   strategy shows its trades and its open trade's entry and stop on the price chart.

Strategy A (the contest bot's rules) is the yardstick and is never retired.

**Looser house rules for the lab** (Brandon, 2026-12-07: room to make mistakes and lose, and to go for big wins):
every lab strategy except A keeps trading down to $100 (contest bot: $250) and only pauses for the day after a 25%
drop (contest bot: 10%). New ideas also try different bet sizes (25-60% a trade) and 1-3 trades at once. Half of
every profit still goes to the vault: that's Brandon's rule. These live under "house" in `lab/strategies.json`.

## Learning when to sell

Every sale (contest bot, live lab and past-price test) is watched for 24 hours afterwards (`bot/afterexit.py`):
- **Sold too early**: the price rose one risk unit (R = how far the trade's first stop was below its entry, 3-15%)
  above the sell price before it fell one R below it. Holding on would have paid.
- **Good exit**: it fell one R first. Holding would have lost, or been stopped out anyway, even if it rose later.
- **About right**: neither within 24 hours.

Each day the job looks at the 3 best strategies with 15+ judged sales. Mostly too early (35%+ and more than good
exits) -> it tests a version with more room (wider trailing stop, starts trailing later, longer before giving up).
Mostly good exits (50%+) -> a version that takes profit sooner. These "learned exits" versions then compete like
any new idea. Files: `data/after_exit.csv` (contest bot), `lab/live-after-exit.csv` (live lab).

## More data (Brandon, 2026-12-07: "try a little of everything")

The lab now runs up to 90 strategies, including fast and loose ones that look for buys every minute, new entry ideas
(momentum bursts, bounces after a drop) and **random-entry controls** (Y, Z; SR for shorts and L7 for limit buys, never retired). The controls answer the most
important question: is a strategy actually better than luck? A strategy that can't beat them has no edge, however
good its numbers look. The daily job tries 40 new ideas a day and gives up to 4 a live trial.

## Entries and exits judged separately (Brandon, 2026-12-08: "the most important part is when to enter and exit")
A strategy's result mixes its entries and its exits, so a good entry with a bad exit looks like a bad strategy.
bot/lab/exitlab.py splits them. For every entry in the 90-day test it:
- measures **entry quality** without any exit rule: did the price go one risk unit up before one down (24 h)?
  Compared with the random-entry controls Y and Z, which have no edge by design.
- replays a **menu of exits** on the exact prices that followed, same stop and costs: targets at 1, 1.5, 2 and 3x
  the risk, holding 1, 4, 12 or 24 hours, and a 2x target with a 12-hour limit.
Everything is split into learn days (first 60) and unseen check days (last 30). When the exit that did best on the
learn days also beats the strategy's own exits on the check days, the daily job tries a version that sells that way
(ids X..., "· exit: target 2R"), judged like any new idea. The table is in lab/backtest/README.md.

## Learning when to buy

Every buy (contest bot, live lab, past-price test) gets a timing check over the 4 hours after it
(`bot/entrycheck.py`): **good timing** (rose half a risk unit before falling half), **bought late** (fell first after
the coin had already run up a full unit in the hour before: chasing), **could have waited** (fell first without
that run-up: a cheaper price came soon after) or **flat**. Files: `data/entry_check.csv`, `lab/live-entry-check.csv`.

The daily job uses it like the exit check: for its 3 best strategies, mostly late / could-have-waited buys -> a
"patient buys" version (limit order 0.5-1% lower, or deeper and longer if it already uses one); mostly good timing on
a limit-order strategy -> a "quicker buys" version that buys straight away.

## What comes before big moves (getting in earlier)

The daily job also studies every 15-minute moment of every coin over the 90 days (`bot/lab/moves.py`): which early
signs (volume building, quiet price, distance from the high, momentum, RSI, up-candle streaks, Bitcoin, time of day)
came before a 4%+ jump within the hour. Signs are found on the first 60 days and must still work on the last 30
(unseen) days, and must make a jump likelier than a drop. Confirmed signs are listed in `lab/moves/README.md` and on
the dashboard, and up to 3 a day become "early signs" strategies (family early_signs, measured by the same code) that
compete like any new idea.

## Stress test (how lucky or risky was it?)

From LuxAlgo's strategy tester (2026-12-08), `bot/lab/montecarlo.py`. Every strategy with 20+ trades in the 90-day test
has its own trades redrawn at random 1,000 times and replayed on $500 with its bet size: chance of ending in profit,
typical / bad-case (worst 5%) / good-case (best 5%) result, typical and bad-case worst drop, and losing streaks. Shown in
`lab/backtest/README.md` and on the dashboard (click a strategy). It ignores the vault rule and the $100 floor, so real
bad cases are a little milder.

## Trading hours ("best hours")

From a TikTok bot's "best hours" tab (2026-12-08), done honestly (`bot/lab/sessions.py`). Five sessions (UTC; Eastern
is UTC-5): Asia 0-7, London 7-13, US morning 13-17, US afternoon 17-21, US evening 21-24. A strategy can set "hours"
(session keys) and then only opens trades in them; exits run any time. Each day the job breaks every active strategy's
90-day trades down by session (dashboard: click a strategy), and for its 5 best strategies with 40+ trades picks the
sessions that made money on the first 60 days. The hours version is tested, and kept only if it made more than the
all-day version on the last 30 days, which the choice never saw (`lab/backtest/README.md`, "Trading-hours tests").
15% of new random ideas also try random hours.

## The lab account (Brandon, 2026-12-09)
The $500 and its rules are the contest's. The lab is set up like a real Coinbase futures account so the rules don't
hold strategies back: every lab strategy except A starts with $10,000, keeps trading down to $2,000 (20%), and places
whole contracts only (one contract is about $470-$1,450 on most coins, so $500 couldn't place most trades). Results are
compared in percent. A winner is tested on the contest rules before any switch, and a real-money account would be
sized to the strategy.

## Where real money would trade: Coinbase US futures (Brandon, 2026-12-08)
Real money would go through Coinbase, not Alpaca. Coinbase US spot costs 0.50% (limit) / 0.90% (market) per order
since Sept 2026, about 1.8% a round trip, which no short-term strategy survives. Coinbase US perpetual-style futures
cost about 0.05% + $0.15 per contract per side, allow longs and shorts, and have an API. So every lab strategy except A
(the contest rules) is costed as a Coinbase futures trade per coin (bot/lab/venue.py: fee + per-contract fee +
slippage, plus 0.001%/h funding for longs and shorts) and trades only coins with a Coinbase US perp contract. The
contract list and sizes come from Coinbase's public product list each day (lab/venue/coinbase_futures.json).

## Short selling (betting on falls)

Brandon (2026-12-08): we're not tied to Alpaca; if shorting makes money, we short. The legal US route is perpetual
futures (Coinbase US perps, Kraken), so lab shorts are modelled as 1x (no leverage) futures positions: 0.05% fees each
way (more than Coinbase's advertised 0.02%), the usual slippage, an hourly funding cost, and a short can lose at most
its stake (`bot/lab/shorts.py`, lab only). A strategy sets "side": "short". Every entry idea and the exit logic run
unchanged on upside-down prices (1/price), so a short breakout is a break below the low and its trailing stop follows
the price down. SA-SR are hand-made shorts (incl. SR, the random short control, and SF/SG, which short when top
traders short); the daily job makes 35% of its new ideas shorts and also studies what comes before big drops
(`lab/moves/drops/`). PF1-PF3 are longs at futures fees (0.05%) to measure how much cheaper fees alone help.
Caveat for real money: at launch Coinbase US perps covered only BTC and ETH; the lab trades all 32 coins.

## Learning from top traders (Hyperliquid)

Brandon (2026-12-08): not to copy top traders blindly, but to learn from their timing to train our bot.
Hyperliquid is a crypto exchange on a public blockchain, so every trader's trades are public (free API, no key).
- **Who:** each day the lab job takes the leaderboard and keeps up to 40 consistent winners (profitable this week, month
  and all-time; $100k+ accounts; month return 3-500%; no market-making/high-frequency bots). `lab/smart/traders.json`.
- **What they do:** the lab service on the server polls their trades every 3 minutes and records buys, sells and closes
  on our coins (`bot/smartmoney.py`). The daily job also collects their last 90 days (`lab/smart/events.csv`).
- **What we learn** (`lab/smart/README.md`, dashboard): their buy timing and exits judged with the same checks as ours,
  how long they hold, what the price did on Coinbase after their trades vs normal, and how often they got into the
  coins our bot bought before us, and how much earlier.
- **Strategies:** SM1-SM4 follow them live (any one buying $25k+, two agreeing, limit buys, big buys with quick
  exits). Live only: the traders are chosen for recent wins, so a past-price test would flatter them.

## Cheaper buying: limit orders

On clean Coinbase prices every strategy lost, mostly to costs: about 0.7% per buy-and-sell (0.25% fee and 0.1%
slippage each way). A strategy can set "entry_order": "limit" to buy with a limit order instead: it waits at the bid
(or "limit_offset" lower) for up to "limit_wait_min" minutes, pays Alpaca's 0.15% maker fee and no slippage, and only
fills if the price trades below the limit (a mere touch doesn't count, since other orders may be ahead). Unfilled
orders are cancelled. The catch: limit buys miss many of the moves that run straight up. LA-L7 are limit versions of
the contest rules, the three closest-to-profitable ideas and the random control, each running beside its twin.
Exits stay market orders (stops have to be sure to fill).

## Market context (Brandon, 2026-12-08: "track everything that could give us an edge")
Price charts alone miss the *why*. The lab now also tracks, for every coin and moment (bot/lab/context.py):
- **Funding** (Hyperliquid futures): who is paying to hold their bet. Big positive = longs crowded, big negative =
  shorts crowded. Crowds tend to get squeezed.
- **Open interest**: how much leveraged money is in the coin, and how fast it's changing: live from Hyperliquid, and 2-hour / 24-hour history from Coinalyze (bot/lab/oi.py) for the daily studies.
- **Fear & Greed** (alternative.me): the market's daily mood, 0 = extreme fear, 100 = extreme greed.
- **Daily trend**: the coin vs its 50-day average, new 20-day highs/lows, 7- and 30-day change, its rank among our
  coins (1 = strongest), and how wild its daily swings are vs normal.
- **Market mood**: Bitcoin vs its 50-day average: up (more than 3% above), down (more than 3% below) or choppy.

Every number uses finished days only, so the past test never peeks ahead. How it's used:
- The **big-move study** now checks these numbers too, so it can find "funding was very negative before the jump".
- New strategy families: **trend_daily** (new 20-day high above the 50-day average, held for days), **strength**
  (buy the strongest coins of the week), **crowded_fade** (bet against a crowded side when price turns), **fear_buy**
  (buy extreme fear when price turns). Each has a short mirror (crowded longs, extreme greed, weakest coins, new lows).
- Any strategy can be limited to a **market mood** (`regime`), and the daily job learns each strategy's good moods
  the same honest way as trading hours: learn on the first 60 days, keep only if it also helped on the last 30.
- The dashboard's **Market context** card shows it all live (updated every 5 minutes by the lab service).
- **Stock market** (Brandon, 2026-12-08: "compare crypto with stocks, maybe we find correlations"): hourly bars of the
  S&P 500 (SPY), Nasdaq 100 (QQQ), Dow (DIA), small caps (IWM), the VIX fear gauge, the US dollar, the 10-year
  Treasury yield, and the crypto stocks Coinbase, MicroStrategy and the Bitcoin ETF IBIT (Yahoo Finance, free).
  Each is measured vs the previous session's close, using finished hours only; outside market hours the last
  session's number stands. Moving *together* isn't enough to make money: the study looks for stocks moving *first*
  (the open, Mondays after a crypto weekend, fear spikes, crypto stocks leading coins). Family **stocks_follow**
  buys coins that lag a rising stock market while it's open (short mirror: falling stocks). Strategies SK1-SK3.

## Rules the daily job follows

- **Add** (up to 3 a day): a new idea with 30+ trades, profit factor 1.2+, a profit overall **and in both halves**
  of the 90 days, worst drop smaller than 30%.
- **Live trial** (when nothing passes): up to 4 of the best new ideas that beat strategy A by 5+ points with 15+
  trades, **made money** and have a profit factor of 1.0+ (idea panel 2026-12-09: A stops trading mid-test after its
  cash floor, so "beat A" alone let in losers). Keeps fresh ideas rotating in.
- **Learned versions must also win on unseen days** (idea panel 2026-12-09): versions built from the same 90 days
  (big-move study signs, learned exits/entries/hours/moods/flips/deploy, settings sweeps; origins study, learned,
  sweep) must also make money on the last 30 days on their own: 10+ trades there, profit factor 1.2+.
- **Retire**: down 50% live; or, after 7+ days live and 8+ live trades, more than 3 points behind strategy A live
  and also losing in the 90-day test (profit factor under 1). At 90 strategies (MAX_ACTIVE), the weakest one 3+ days old makes
  room for a better newcomer.

- **Live-only strategies get 14 days** (idea panel 2026-12-11): strategies no past-price test can judge (top-trader
  followers, family smart_money) can't be retired to make room until 14 days live (the 4 youngest at most); before,
  SM1-SM4 were retired after 1.5 days with 0-1 trades.

Claude can also add or retire strategies by hand (edit `lab/strategies.json`, note it in `lab/changes.json` with
"by": "Claude"), and add new entry ideas in `bot/lab/signals.py`.

## Settings sweep (Brandon, 2026-12-08: "are we throwing away winners because of their settings?")
Every day the daily job takes the 3 best strategies (30+ trades, profit factor 1.1+) and tests each with one
setting changed at a time: every entry trigger x0.75 and x1.33, the stop x0.75 and x1.5, the time limit halved
and doubled. A strategy's neighborhood is **robust** when 60%+ of the changed versions still make money. Only then
may a changed version join, and only if it beats its parent by 3+ points. Ids N..., tag "settings sweep".
Random new ideas (40 a day, random settings) and the exit menu with stop widths (1x, 1.5x, 2x) cover the rest.

## The 2-year check
bot/lab/longcheck.py, weekly on GitHub (Sundays) and on demand: the contest rules, the random controls and the
best strategies of the daily job, replayed on 2 years of 15-minute prices with market context, in four 6-month
periods that each start fresh (lab strategies $10,000, A $500). Fair to every strategy (Brandon, 2026-12-09):
- periods a strategy sat out (under 5 trades, e.g. one built for falling markets) don't count against it;
- under 50 trades over the 2 years = "too few trades to judge yet", not a fail;
- holds up = profit in all but one of the periods it traded, profit factor 1.1+, and a profit on average in the
  periods that don't overlap the 90-day test it was picked on.
Before giving up on a strategy it says **why it doesn't work**: wrong side, no edge before costs, entries no better
than random, exits giving the gains back, or the wrong market. Then it tries one fix per strategy, chosen on the
first 6-month period only (market filter, a better exit, waiting for a cheaper entry, or flipped; periods 1-2 until
2026-12-12); a fix that passes on the other periods and also makes money on average in the later periods outside the
90-day test **rescues** it into the lab (RS ids). Results: lab/longcheck/README.md.
Since 2026-12-10 (idea panel): random shorts (SR) are a control in the 2-year check too, and shorts are judged against
them, not against random longs; every entry idea is also run with one pre-set slow exit ("~H48": held 48 hours, fixed
8% stop, no trailing stop or target, half the size), next to random entries held the same way, to test whether our
exits give back what our entries find (idea P12100101; verdict rules frozen in lab/panel/ideas.json).
Since 2026-12-11 (idea panel):
- **Best period removed.** A strategy that holds up must also make money on average over its unseen periods with its
  single best one removed (with fewer than 2 unseen periods it traded in: over all of them). One +149% half-year on 22
  trades carried BE1@4h. The same rule covers rescues and chart-size joins.
- **No judging on the data a strategy was picked on.** A strategy may carry "chosen_on" ({"by", "from", "to"}): periods
  (and deep-check years) overlapping that window are marked "in-sample" and left out of its verdict; with fewer than 2
  left it is "in-sample: forward test only". Chart, exit, H48 and rescue versions inherit it. MS1-MS3 and G6 carry it
  (their filters were chosen from the deep check's 2020-2026 results).
- **Random twins at the rate the engine really looks.** Both checks step every 15 minutes and trade only coins with a
  Coinbase perpetual (24 of the 40 watched in the 2-year check, 12 of 14 in the deep check), so the twin's chance per
  look is set from those looks (and only on days in a strategy's market states and in its hours). Before, 5-minute
  strategies' twins made about a third of the trades they should, and state-gated twins almost none. The twin's trade
  count is saved and shown; a period or year where it closed fewer than 20 trades isn't counted for "beats random".
- **Finalists stay.** The strategies the previous run found holding up, rescued or with a real entry edge stay in the
  next run even if their 90-day result drops them from the top 12.
Since 2026-12-12 (idea panel):
- **Finalists stay in the lab too.** Making room never retires a strategy the latest 2-year run found holding up (any
  chart size), rescued or with a real entry edge, the parent of an active chart or rescue version, or one asked for by
  name in the deep check; with nothing else to retire, the newcomer waits. G5 and W120903 (2-year finalists) had been
  retired for idea-pipeline joins picked on the 90 days. At most one idea-pipeline fix joins per idea a day (4 of 8
  joins on 2026-12-12 were fixes of MD1), and the change log says who the room was made for.
- **Rescues aren't judged on what their fix was picked on.** The fix is picked on period 1 only, which becomes the
  rescue's chosen_on (in-sample); "later" is the periods outside that window and the 90-day test (2-3). Rescues that
  joined earlier get periods 1-2 of the run that rescued them (`python -m bot.lab.longcheck --backfill-chosen-on`).
- **Beats random only on unseen periods.** The entry-edge check leaves out periods overlapping the 90-day test or a
  strategy's chosen_on, like the holds-up rule.
- **Twins of gated strategies.** A random twin's chance per look counts only the looks where the strategy's "when"
  condition and market moods are open (sampled from the same context the engine reads); W121103's twin had made 103
  trades to its 247.
- **Bitcoin's move taken out** (bot/lab/hedge.py, rules frozen in lab/panel/ideas.json): every short and random shorts
  in the 2-year check (P12100102), and the two declared momentum tries next to random longs held 48 h in the deep
  check (P12120101): hedged % = trade % - side x beta x Bitcoin's % over the hold - 0.2% x beta, beta from the 30 days
  before the entry day. Bitcoin's own trades are left out. Tables in both READMEs.

## The deep check (since 2020)
bot/lab/deepcheck.py, started when the 2-year check finishes (GitHub workflow_run, since 2026-12-10; the 2-year check
itself reruns on every lab-code change and weekly): every strategy that holds up, was rescued, or whose entry beat random
entries, replayed year by year since 2020 next to random entries with the same exit. Since 2026-12-10 it rebuilds the
market context that has history back to 2020 (daily trends, 7-day ranks, Bitcoin's trend, Fear & Greed); before that
it ran with none, so every strategy reading it (flush bounce, market moods, "when" conditions) never traded. Strategies
that need funding, stock-market or open-interest history are listed as "can't be deep-checked"; one kept out only by a
"when" condition on such data is also run without it (id "~no-..."), which judges its entry and exit. Contract fees
use today's contract values, so old years aren't charged as if contracts were tiny.

## US-close fade and placebo hours (idea panel 2026-12-09)
Family us_close_fade (bot/lab/signals.py): on NYSE days, at the close of the candle ending 4 PM New York time, buys
BTC/ETH/SOL/XRP after a 1%+ fall in that hour while Bitcoin fell 0.4%+ (short version: after a rise), stop 1.5x the
hour's move (1.5-4%), sells at 1x the risk or after 4 hours. Why: ETF market makers trade at the 3-4 PM benchmark
rate, which can push prices away from fair value. UC1/UC2 trade it; UC3-UC6 run the same rule at 11 AM and 2 AM as
placebos: if they do as well, the US close isn't the reason. Strategies marked "long_check" are always in the 2-year
check, since they trade too rarely for the 90-day test.

## The idea pipeline (2026-12-10)

Brandon: every idea that fails gets reviewed and retested before it's given up on. Failed ideas (strategies retired by
anyone, and new ideas that picked the right side but lost) go into review (bot/lab/pipeline.py): the failure is
diagnosed, and fixes set before testing (the other side, bigger charts, other exits, a wider stop, limit buys, market
states, then combinations of the best ones, plus the idea rescuer's own fixes, docs/rescuer.md) run in the next daily
90-day test. A fix that passes joins the lab and goes to the 2-year check, then the deep check. Enough is enough: shelved
after 3 rounds of up to 5 fixes with none passing, or at once when no version shows any direction before costs. All of
it is in lab/pipeline/README.md.
Since 2026-12-11 (idea rescuer): ideas no past-price test can replay (top-trader followers, 1-minute looks) are listed
"live only" and get no fixes; a fix with a market-state gate set before testing may sit out a half of the quick test
(under 5 trades, no more than -1%), like the 2-year check's sat-out periods. The rescuer's daily review is in
lab/pipeline/audit/.
Since 2026-12-12 (idea rescuer): a gated fix that passes only by sitting out a half must also beat random entries of its
side opened the same days (+-1) by 0.3% a trade (the quick test's random control under the same gate); the rescuer's
fixes are queued first, then the idea that has waited longest, then the fewest rounds; placebo controls (UC3-UC6) are
shelved, not rescued; an idea whose strategy is back in the lab gets no fixes while it trades.

## Chart sizes and coins (2026-12-09)

A strategy reads 15-minute candles unless its "chart" setting says 60 (1-hour) or 240 (4-hour); its signal, stop size
and trailing stop are then measured on those candles. The 2-year check runs every strategy it checks on all three, and
each chart size is judged as its own strategy: one that only works on 1-hour candles is fine. It also counts the coins
each made money on: working on many coins is evidence, one coin can be luck. Winners are re-run next to twins with the
same exit but random entries (and, for time-of-day rules, other hours) to check the entry is what makes the money.

## Every signal, no account rules (Brandon, 2026-12-09: "I don't want the rules we set to make us miss a winning strategy")
The account rules (1-3 trades at once, bet size, whole contracts, cash floor, daily pause, 2-hour wait after a loss)
make a strategy skip signals, and skipped signals were never scored. The daily 90-day test now also scores **every**
signal on its own (bot/lab/rawsignals.py): its own stop and exits on the prices that followed, one trade per coin at a
time, market fills at the coin's real costs, shown before and after costs and on the unseen last 30 days. Costs stay in:
real money pays them. Compared with the random control's raw signals (Y).
- **Hidden winner**: raw signals make money after costs, beat random by 0.2%+ a trade, win on the last 30 days, but the
  strategy's normal run lost. The rules, not the idea, are losing. The daily job then tries a "more room" version (ids
  MR..., up to 6 trades at once at 16%, no wait after a loss), judged like any learned version.
- Where: lab/backtest/README.md ("Every signal, no account rules"), and on the dashboard (a "hidden winner" tag; click a
  strategy for its raw numbers). The 2-year check doesn't run it yet.

## Flush bounce and breakeven stops (Claude review 2026-12-09)
- **flush_bounce** (bot/lab/signals.py): after a coin fell 8-25% over the last 3 finished days (market context "ret3",
  daily closes, so no peeking), buys the first up candle while the price is still near its 12-hour low, and holds for
  days with a wide stop and a fixed target. From Grok's 3-year flush study and our 2-year check (bounce entries beat
  random ones). The short mirror shorts a 3-day rip that turns down. G5 is the hand-made version; random ideas explore it.
- **breakeven_r** setting: once a trade is up that many risk units, its stop moves to the buy price +0.3% (costs).
  Lab only (the contest rules don't have it). BE1 tests it on S120734 beside its twin; 1 in 5 new random ideas try it.
- **2-year rescues** now retire the weakest strategy to get into a full lab; making room never retires A, Y or Z and
  only trusts live results after 8+ live trades.

## Selling climax and Bitcoin leads (Claude review 2026-12-11)
- **capitulation** (bot/lab/signals.py): a fall of cap_drop+ within the last cap_look candles (12 hours on 15-minute
  candles, 1-2 days on 1-hour ones) whose low came on a volume climax (cap_vol x the window's usual volume), then the
  first up candle while that low holds. Stop just under the climax low; short holds (6-24 h) with a fixed target. Why:
  both labs find only big, fast flushes bounce for real, and Grok found the bounce is given back between 24 and 48
  hours; our other bounce ideas look only at the last 2 hours (drop_bounce) or 3 whole days (flush_bounce). CP1 (15-minute)
  and CP2 (1-hour) are hand-made versions, in the 2-year check from the start. The short mirror is a blow-off top.
- **btc_lead**: when Bitcoin rose lead_btc+ over the last lead_bars candles and a coin moved no more than lag_frac of
  that, buy the coin before it catches up (short: Bitcoin fell, the coin hasn't yet). From Grok's order-flow research
  ("Bitcoin leads alts", the one rule there still showing an edge); G7 is the hand-made version.
- About 1 in 7 of the daily job's new ideas tries one of the two; about a third of new flush-bounce ideas sell within 24 hours.

## When a strategy is good enough for the contest bot

(Also required: stress test 80%+ chance of profit, bad case no worse than -15%.)

All of these, then Claude proposes it to Brandon with the numbers (a pull request), and only switches on his yes:
- Beats strategy A in the 90-day test **in both halves**, profit factor 1.3+, 30+ trades.
- Beats strategy A live over 2+ weeks and 15+ closed live trades, with a worst drop no more than 1.5x A's.
- **Holds up in the 2-year check** (lab/longcheck/README.md): made money in 3 of the 4 six-month periods, profit
  factor 1.1+, 50+ trades, and over the 3 periods that don't overlap the 90-day test it was picked on: profit in 2
  of them and a profit on average (added 2026-12-09). 90 days can be one kind of market; Grok's 3-year tests show most short-term winners fade.
- **Lasts since 2020 in the deep check** (lab/deepcheck/README.md, added 2026-12-09 after Grok showed the 11 AM short
  that won every period of our 2 years lost badly over 2020-2024): made money in all active years but one, beating random
  entries with the same exit, in years Bitcoin rose and years it fell. Two years can be one kind of market.
- **Still makes money with costs doubled** in the 2-year check (live results usually come in 30-50% below tests; added
  2026-12-09 from Brandon's outside-AI checklist).
- **Works in more than one market state** (bull / bear / sideways, bot/lab/regime.py), unless the state is part of its
  rule, set before testing. A strategy that only wins in one kind of market fits that market, not an edge.
- **Big-firm scorecard, as evidence grades, not pass/fail** (added 2026-12-09 from Brandon's "how would a big firm
  test this" checklist; changed the same day after Grok's pushback and a check of our sample sizes). A hard t-stat 3
  or deflated Sharpe 0.95 on 90 days fails even a strategy with a genuinely excellent Sharpe of 3, every time, so
  those would only block real edges. The hard tests stay the unseen data above. The proposal to Brandon shows: the
  evidence grade from the 2-year check's unseen trades (t-stat: strong 3+, fair 2-3, weak under 2), its alpha and beta
  against Bitcoin (a strategy that mostly follows Bitcoin has to say so), and a warning if its 90-day Sharpe is above 3
  (likely fit to old prices). A "weak" grade is allowed to switch only with Brandon told plainly that it's weak.

## Honest limits

- Past results can be luck that only fit that stretch of history. That's why the live lab has the final say.
- The past test checks stops against each 5-minute candle's low; the live lab and contest bot check the live price
  every few seconds, which is a little better.
- New ideas are random combinations within sensible ranges; a few will look good by luck. That is what the both-halves rule and the live trial are for.
- The live lab ignores the daily market view (risk-off, avoid/favor coins) so it measures the strategies alone.
