# What we learned from Grok's lab

Brandon shares data between the two labs (2026-12-08). Rules both labs agreed on:
- Share facts (trades, test results, studies), not bots. Each lab invents and judges its own strategies.
- A borrowed idea must pass our own tests on our own data. It's tagged `origin: "grok"` ("idea from Grok" on the
  dashboard) and borrowed ideas stay at or under a quarter of the lab.
- Something that works in both labs, tested differently, is the best evidence we can get. Something that works in
  only one is unproven.
- Split of research so the labs don't duplicate: Grok owns order flow, liquidations and the meme-wallet study; we
  use its results there as data. We focus on market context (mood, trends, Fear & Greed), economic/stock-market
  days, Coinbase listings, token unlocks and shorts. Both track funding and Hyperliquid top traders (a cross-check).

Raw data: Grok's private repo `bseibert2011/grok-lab-feed` (rebuilt every ~10 minutes; start with its README).
It is private, so its raw files are not copied into this public repo; only our own summaries are kept here.

## Export of 2026-12-08

**How Grok tests differently.** 3 years of history (2023 to 2025-12-05, walk-forward in 3 folds) plus a held-back
last year, on 107 Coinbase coins. We test 90 days on 32 coins. Its pass mark: profit factor 1.1+ on 50+ unseen trades.
Its live "tape" takes every signal as a $100 trade at the real bid/ask (2,029 trades in 16 hours).

**Where the labs agree**
- Costs decide everything. At Alpaca's 0.25% fees nothing passes in either lab; at futures fees (0.05%) a few do.
- Top Hyperliquid traders: their shorts are slightly positive after costs (4h profit factor 1.13 on 269 entries),
  their buys lose badly (0.46 on 51). We found the same: mostly shorts, buys too small to cover costs.

**Where they disagree (needs work)**
- Time of day. Grok's session test found nothing that survives (0 of 546 tries over 3 years). Our US-daytime
  early sign survived our 30-day holdout, so it stays, but it counts as "one lab only".
- Shorts. Over 3 years Grok's short versions lose even in bear markets (profit factor 0.7-0.9 at lab costs). Our
  best result (MD2: short the contest setup in a down market, +28% in 90 days) comes from one sell-off. Before any
  short goes to the contest bot it must pass a long-history check.
- Exits. Grok tested our trailing stop + "give up after N hours" exits on its entries over 3 years: they lost to a
  plain fixed target at 2.5x the risk (median profit factor 0.46 vs 0.53). Our 90-day tests favored trailing stops.
  G3 and G4 test Grok's exit on our entries.

**The one robust result in Grok's lab** came from our idea: the 8% drop bounce (our S120731) with Grok's fixed
2.5x target, at futures fees: profit factor 1.24-1.36, positive in every test period and the held-back year.
At Alpaca fees it only breaks even. We run it as G1 (futures fees) and G2 (Alpaca fees).

**Grok's live tape (16 hours, one market mood, overlapping trades):** -1.1% per trade on average, shorts much worse
than longs during an overnight bounce. Too short to conclude anything yet.

**Borrowed (2026-12-08):** G1, G2 (drop bounce with fixed target), G3 (MD2 with fixed target), G4 (PF1 with fixed
target). Lab code: `take_profit_r` setting = sell when price reaches entry + that many times the risk.

**For our own to-do:** a long-history check (2+ years) of our top strategies before any contest switch; Grok's
3-year results show 90 days can mislead.

**First test on our data (90 days, 2026-12-08):**
- G1 (bounce + fixed target, futures fees): +16.1%, profit factor 1.17. Our own version with our exits (S120731):
  -3.9%. Grok's exit turned our losing idea into a winner here too: the first result both labs agree on. Still
  lost money in the second half of our test, so not proven yet.
- G2 (same at Alpaca fees): +8.3%, profit factor 1.06. Fees again.
- G3 (our down-market short with Grok's fixed target): +17.5% vs +28.5% with our trailing stop. Our exit wins here.
- G4 (volume spike with Grok's fixed target): +11.8% vs +10.4% with our exit, about a tie. The daily job then made a
  market-mood version (R120803): +22.0%, profit factor 1.74, made money in both halves.
- Reading: fixed targets suit bounce trades (they snap back a set amount); trailing stops suit trend trades,
  like shorts in a falling market.

## Feed update 2026-12-08 (bseibert2011/grok-lab-feed)

- **Most strategies have no edge even before costs.** Grok re-scored its 210 test versions at zero fees: the middle
  one has profit factor 0.98 and random entries 1.02. Costs don't create the losses, they just reveal them. The
  question for any strategy is whether it beats random entries before fees, not only after.
- **The drop bounce survives real US costs.** At Coinbase US futures costs on the 21 coins it lists: profit factor
  1.65 (1h) and 1.51 (15m) over 3 years, 1.76 and 1.92 in the held-back year. It stays above 1.1 until costs pass
  0.8% per side, so it doesn't depend on cheap fees. Grok's own caveat: with ~210 versions tested, a few passes
  happen by chance, so it needs live paper trades before real money.
- **Where shorts could really trade (Grok's venue research):** Coinbase US perp-style futures is the only venue that's
  legal for US retail, allows long and short, and has a bot-usable API. All-in cost is about 0.08-0.16% per side
  on BTC/SOL/XRP/LINK/DOGE and 0.3%+ on small contracts. Our lab's futures model (0.05% + slippage) is close on big
  coins and too cheap on small ones. Only 21 coins are listed there, so a short strategy on other coins could not be
  traded for real. To do: limit futures/short strategies to listed coins and use per-coin costs.
- Grok's live tape (now 1,021 closed trades over about 18 hours): still losing overall (-1.3% per trade); no
  drop-bounce trades closed yet.


## Cross-check 2026-12-08 afternoon (our new tools vs Grok's sweep)
- **Both labs agree: entries matter more than exits.** Grok: the entry explains 54-79% of results, random entries lose
  with all 448 exits. Ours: the contest bot's entries go up first 49% of the time, random 46-50%; no exit on our menu
  rescues random entries (best -0.9% per trade on unseen days).
- **Stops: partly agree.** Grok: stops too tight. Ours: 1.5x-2x wider stops help a little on good entries (S&P short:
  +4.1% -> +4.5% per trade on unseen days), not on random ones. Wider stops are tried daily now; no blanket change.
- **Drop bounce: labs disagree.** Grok's 3-year test passes it at Coinbase futures costs; our 2-year check fails G1
  (-11% per 6 months). Different stops/exits and coin lists; worth a closer look by the panel.
- ~~Our only 2-year survivor so far: X120804~~ Corrected 2026-12-09 (idea panel): that run used the old cost model. With US-only Coinbase futures costs X120804 makes -10.7% per 6 months (PF 0.88, 2 of 4 periods). No strategy of ours holds up over 2 years yet; best is N120816, +3.9% per 6 months, PF 1.04.

## Feed check 2026-12-08 night (9:15 PM ET)
- **Both labs: the bounce lives on crash weeks.** Grok's new stop study (its live bounce, 298 unseen trades 2024-25):
  profit factor 1.60, but the 5 best weeks make 104% of the profit; without them it loses. Matches our side: G1 is
  -4.0% in 90 days (PF 0.87, 33 trades) and -51% per 6 months over 2 years. Our latest 2-year run passes nothing
  (15 of 15 fail, X120804 included; that run used wrong international-contract costs, but the corrected run also passes nothing). Grok: wider stops (4.5-5.5 ATR) look a bit better, not significant; re-buying
  after a stop and 7-day holds hurt.
- **Candle patterns don't find bottoms.** Hammers, divergence, RSI<=25 at a new low are 3-4x likelier at a swing low,
  but 85-90% are false alarms and they lose when traded (PF 0.76-0.88 unseen). Only big, fast flushes pay: 3-day drop
  of 15%+, held 96h, PF 1.88 on 277 unseen trades, but 1.01 in the held-back year (Grok: watch-only). Our lab keeps
  under 15 hours of 15-minute candles, so it can't test this without code: an idea for the inventor panel.
- **Opportunity screens agree: +1.5R moves are common, direction is the problem.** Grok: entering at the day's open,
  22% of coin-days reach +1.5R long and 23% short (no better than a random walk); ours (any 15-minute close): 43% / 48%.
  Grok (4 years): quiet volatility predicts *a* move, not its direction; 0 of 42 direction rules pass its multiple-
  testing check. Ours also lists low 3-day swings before weekly shorts; our direction signs rest on 60 days only.
- **No on/off switch works (Grok deploy map):** regime gates never beat shuffled data (p 0.17-0.93); random entries
  "improved" as much as real strategies, so the gain was the market, not the gate.
- **Alpaca prices flatter backtests (agrees with our data check).** Same strategy on Alpaca vs Coinbase candles: PF
  1.20 vs 0.64; 37% of Alpaca target hits never traded on Coinbase. We found most Alpaca candles have zero volume.
  Our lab already tests on Coinbase prices; the contest bot's own backtests deserve the same doubt.
- Grok's tape (1,652 closed, ~28 hours, one mood): -1.7% per long, -1.5% per short. Order-flow rules: none has 30
  separate windows yet. Panel note: G1 and G2 now give identical results, so G1's futures-fee setting may be ignored.
- Borrowed nothing: no new idea passes both Grok's gate and its held-back year, and the 3-day flush needs code.

## Feed check 2026-12-09 morning (8:15 AM ET)
- **Grok's tape, 3,098 closed trades in ~40 hours (1,431 new overnight): still losing.** Overnight: longs -1.4% per
  trade (PF 0.44, 527), shorts -1.5% (PF 0.31, 904). Shorts were crushed as prices rose after midnight UTC (PF 0.02-0.10,
  1-9% winners); longs nearly broke even then (PF 0.84-0.88). At US futures costs the whole tape scores PF 0.24
  (longs 0.49, shorts 0.07 on 1,035 tradable trades). Mostly one mood (quiet chop), overlapping variants: no pattern yet.
- **Exits leak in both labs, in opposite ways (Grok's exit-capture study, not noted before).** On 945 tape longs, 26%
  were up 1R+ at some point, yet 44% of those closed at breakeven or worse; 15% of stopped trades had been up 1R first.
  Ours: our trailing stops "sell too early" on ~40% of contest-style trades. Hypothesis for the inventor panel: a stop
  moved to breakeven after +1R (our lab has no such setting yet, so it needs code).
- Nothing new to trust elsewhere: no new 3-year PASS (Grok's newest frozen ideas, deep bounce and 3-day flush, have 0
  signals so far); order-flow rules have 387 events but in only 4-5 separate hours (none near 30 windows); 4 new top-
  trader entries; Grok's live paper bot $500 -> $485 (5 volatility-squeeze trades, 2 stopped out, 2 open).
- Our side: G3 +8.1% (PF 1.21) and G4 +8.7% (PF 1.22) in 90 days; G1 now -6.8% (PF 0.84, 34 trades), worse than our
  own exit (S120731, -1.6%). No live G-trades closed yet (~1 day).
- Borrowed nothing: no new idea passes Grok's gate, and the lab is at its 90-strategy cap.

## Feed check 2026-12-09 night (9:15 PM ET)
- **Both labs now fail the drop bounce over long history.** Grok's strict new test (PRO_GATE, top-25 coins since 2019
  *including dead ones* like LUNA and FTT): profit factor 0.92, 6 of 12 half-years up, about -64% a year at live size.
  It passes only on today's 14 surviving coins (PF 1.44). Re-scored by crash day (R15): 80-85% of its trades fall on
  days when 3+ coins crash together, and on all 107 coins the held-back year loses (PF 0.81). Our 2-year check already
  failed G1. So the earlier 3-year "pass" came from picking coins that survived, plus a few crash weeks.
- **But the bounce's entry is real. The trading rules eat it, and both labs agree.** Grok's raw-signal test (BARE_SIGNAL): of
  666 crypto cells, the only 16 that pass strictly are all the drop bounce: +2.3% a signal one day later after futures costs
  (t 8.6), positive every year 2022-25. Our raw test says the same about G1: +0.96% a signal after costs (51 signals,
  also positive in the last 30 days), yet its normal run is -9.9% ("hidden winner"). Grok's warning: signals bunch on
  crash days (the top 5 days carry 27-72% of the edge), so a real account gets much less.
- **Nothing new passes.** The 11 AM short failed all 5 checks: 11 AM was the worst of 24 hours, and it lost even at zero cost (768 trades).
  The machine-learning entry/exit models (R15X) beat a coin flip, but 0 of 24 make money after costs; they mostly learn the BTC trend.
  The "BTC down 6%+ in 24h" crash bounce was strong before 2025-12, then flat in the held-back year (~25 crash days).
- **Order flow: 7 of Grok's 12 rules now have enough events, and all 7 show no edge** (CVD, book imbalance, big prints, Coinbase
  premium, perp basis, OI follow/flush: negative after perp costs on 83-562 events). Still collecting: market-wide
  liquidation fade (+0.97% at 1h, but all 16 events fell in one window) and BTC-leads-alts (+0.17% at 15m, t 2.7, 23 windows).
- **Hyperliquid top traders (their fills since Oct 2024): 12 of 15 made more shorting than buying.** Longs are 65% of
  the total only because one trader made $18.9M long. This matches our finding (mostly shorts).
- **Grok's tape: 4,443 closed (1,345 new), -1.3% a trade (PF 0.45): longs -0.6% (PF 0.70), shorts -2.1% (PF 0.24).**
  Which side won flipped with the market: between 12 and 18 UTC longs made +1.2% and shorts -2.8%, then the reverse. Still no pattern.
  Our side: the lab's live run restarted at 14:01 UTC and no G-trades have closed yet. 90 days: G3 +9.0%, G4 +9.9%, G5 +7.4% (25 trades), G1 -9.9%.
- Borrowed nothing: nothing new passes Grok's gate, and the lab is at its 90-strategy cap (4 Grok ideas active).

Grok changed (Dec 9; its change log started today; [contest] = Grok's live crypto bot; ours checked read-only):
- 10:29 AM [contest] $250 floor now tested on total value (vault included), re-checked every cycle, no permanent halt.
  Banking profit could trip the old floor. Ours already works this way (fixed today, bot/ledger.py).
- 10:29 AM [contest] Cooldown now starts after 5 losses in a row, not 3 (lab replay +1.4 to +8 points). Ours has no streak
  rule, only a 2-hour wait on a coin after a loss there.
- 10:29 AM Shadow A/B arms for the bounce (current rules, old cooldown, 10-15% drop, 3x wider stop, 48/72h holds without a stop).
- 10:31 AM [stock] $1,000 floor tested on total value too; gap-fill moved to forward-only (entering 1-5 min late costs 0.51%
  a trade); momentum stop widened 3x (undone at 11:00); probation guard now uses a trailing 183-day drawdown; more hold/stop shadows.
- 10:56 AM [contest] Per-coin slippage raised (AVAX/BCH/LTC/XTZ/BAT 20 -> 30 bps; LDO/ONDO 25; HYPE 24; POL 22) because
  real Alpaca spreads were wider. Ours buys at the live ask and sells at the live bid, plus 0.1%, so spreads are already counted.
- 10:56 AM Shadow arm: a 12-positions-at-8% book for the bounce.
- 11:00 AM [stock] Momentum demoted to probation (survivor-free PF 1.05); the 3-day drop moved to forward-only (failed walk-forward);
  drawdown guards now come from Monte Carlo; live universe is now the S&P 500 + ETFs only; max open positions 8 -> 10; slot-split shadows added.
- 11:14 AM [stock] Leveraged/inverse ETFs excluded from live entries (weaker on the tape: PF 0.96 vs 1.08).
- 12:32 PM Shadow arms: daily risk caps (1.5/2.5/4%) and scaling in by thirds, so a crash day counts as one bet.
- 12:43 PM [contest] Live sizing: 3 positions at 30% -> 12 positions at 8%. On a $10k replay: -49%/-54% -> +13%/-21%
  (Alpaca/Coinbase prices). Bounce trades on one crash day are one shared bet. Ours: 2 positions at 40%.
- 12:43 PM [contest] Cooldown changed again: 5 losing days in a row -> 12h pause (instead of 5 losing trades). Shadows compare 2/3/5 days and off.
- 12:43 PM [contest] Buying-power guard: skip an entry bigger than the free cash. Ours already caps each buy at the free cash (bot/run.py).
- 12:58 PM Change log started.
- 1:27 PM Feed builder fixed (it had stopped publishing at 9:47 AM); lab watchdog gives more time before restarting (300 -> 900 s).
- 5:28 PM Moved to a bigger server (shared CPU was being taken by other users 30-50% of the time); more memory for the order-flow collector.
- 5:50 PM New forward shadows: a 5.25-ATR stop, 7/15%/24h variants, position caps 12/24/off, Coinbase-21 coins only,
  24h hold without a stop. Also a new 11 AM short forward test from Dec 10, which only watches (its 3-year test failed, see above).
- 5:59 PM The same shadow arms logged again automatically. Its "why" (a watchdog restart) looks copied from another entry.
- Also in the reports, not the log: a clock bug in Grok's timeframe sweep meant the 96-hour time limit never fired.
  Grok has not fixed the sweep yet. Our lab doesn't share that code or its pandas time maths (checked read-only), so it's not affected.

## 2026-12-09 night: the 11 AM short, rule by rule (Brandon asked to compare the test settings)
Same idea, small differences. Ours: Coinbase 15-min candles; coin +1% from 10 to 11 AM ET AND Bitcoin +0.4% that hour;
NYSE trading days only; stop 1.5x the hour's move (1.5%-8%; the label "stop x2" was wrong, it didn't change this
stop: fixed in exitlab.py); target 3R; out after 48h; Coinbase US futures costs. Grok's: Binance futures 1-hour
candles (Coinbase spot cross-check agrees); coin +1% hour; stop 2x the 1-hour ATR (1.5x and 3x same answer); target
3R; 48h; 0.07%/side and real funding; fills at the next candle's open. On the same 2 years both labs got nearly the
same result (ours +9.0/+11.8/+3.2/+14.7% per 6 months, Grok's +2.1/+15.1/+4.8/+18.5%), so the settings aren't the
difference: the years are. 2020-Nov 2024 (Grok): -85%, worst of 24 hours, loses even before costs, in rising and
falling Bitcoin months alike. Our deep check reruns our exact rules on 2020-2024.

## Feed check 2026-12-10 morning (8:15 AM ET)
- **Grok's tape: 5,267 closed (824 new), -1.2% a trade on the new ones (PF 0.45): longs -0.7% (PF 0.61), shorts -1.5% (PF 0.36).**
  Overnight (Dec 10, midnight to noon UTC) nearly everything hit its stop on both sides (437 of 463 closed trades opened today; win
  rate 0-15%), mostly 15-minute strategies in a choppy, risk-off market. Only two families were positive on 40+ new trades:
  hammer-sweep longs (+1.1%, 44) and RSI-2 mean-reversion longs (+0.3%, 73). One night, and 824 trades are only 412 coin-hours: a hypothesis.
- **Two Dec 9 evening reports we hadn't noted, both fail.** CRASH_BASKET: buying BTC or BTC+ETH after a crash day (3+ coins
  crashing) earns nothing (18 arms, -0.85% to +0.15% a trade, 2024-25), so the bounce's edge is in the coins that crashed, not
  the market's rebound. Best arm (buy the coins that signalled, hold 24h, no stop): +1.25% a crash day, PF 1.56, but t 1.45 on
  76 days and a -51% worst drop. **Holding 48h lost in every arm (-0.7% to -1.4%): the bounce gives its gain back between 24h
  and 48h.** FORECAST_FC1: 0 of 21 simple predictors (momentum, reversal, volatility, funding, ETH/BTC, breadth) called BTC's
  next day better than "always up", so Grok adds no market-direction filter.
- **Both labs point the same way on the hold.** Our 90-day test: G1 (8% drop bounce, 96h limit) -7.6% on 34 trades (PF 0.80),
  while our short-hold bounces (6-12h) are already in the lab. Grok's 24h hold is a lead to watch, not a pass. 90 days:
  G3 +11.5%, G4 +11.6%, G5 +9.1% (25 trades). Live since Dec 9: G3 and G4 one loss each (-1.9%, -1.4%); G1 and G5 no trades yet.
- **Grok's live paper bot ($500 start): $488, one position open (DOT, +2.8%), no new trades since BONK stopped out Dec 9.**
  Its frozen entry/exit candidates have 0 signals so far. Order flow, Hyperliquid traders and meme wallets: no new review since
  Dec 9 morning; the opportunity screen was rebuilt with the same verdict.
- Borrowed nothing: nothing new passes Grok's gate, and the lab is at its 90-strategy cap.

Grok changed: nothing since the last check. Its change log's newest entry is still 5:59 PM Dec 9 (listed above).

## Feed check 2026-12-10 night (9:15 PM ET)
- **Grok's tape: 6,706 closed (1,439 new, 752 coin-hours), -1.2% a trade (PF 0.47). Longs -2.2% (832, PF 0.19, 13% wins);
  shorts +0.3% (607, PF 1.19).** Most were Dec 10 entries stopped out (983 of 1,439 hit the stop). Best on 100+ new trades:
  RSI-2 shorts +1.9% (108, PF 3.0) and hammer-sweep shorts +1.0% (102, PF 1.6); shorts won only in choppy markets
  (+0.6%, PF 1.45) and lost when coins were already trending down (-1.2%, PF 0.30). Random-entry longs lost too (-2.4%, 30).
- **Our lab agrees on the day:** since this morning 44 long closes averaged -1.4% (PF 0.18, 20% wins) and 15 short closes
  +0.1% (PF 1.09). Both labs: long setups were stopped out all day, shorts roughly broke even.
- **One day flips the picture, so it's a hypothesis, not a finding.** This morning Grok's shorts were the worst side (-1.5%,
  PF 0.36). Over the whole tape every strategy with 100+ closes still loses (longs -1.45% on 3,487, shorts -1.27% on 3,219;
  RSI-2 shorts -0.6%, PF 0.65 on 629).
- Grok's live paper bot: $489 (was $488 this morning), still only DOT open, no new trades. Its frozen entry/exit
  candidates: 0 closed signals. No new backtest report, order-flow, Hyperliquid-trader or meme-wallet review since Dec 9.
- Our borrowed ideas live: G3 and G4 one loss each (unchanged); G1, G5, G6 (added today, forward-only) no trades yet.
- Borrowed nothing: nothing new passes Grok's 3-year gate, and the lab is at its 90-strategy cap.

Grok changed: nothing since the last check. Its change log's newest entry is still 5:59 PM Dec 9. One older entry now shows
that wasn't in our notes: Dec 9 7:40 AM [stock] the day-trade (PDT) count limit was turned off after FINRA replaced it
(Brandon approved). Stock bot only, not the contest.

## Feed check 2026-12-11 morning (8:15 AM ET)
- **Grok's tape: 7,971 closed (1,265 new, 646 coin-hours), -0.3% a trade (PF 0.86). Longs -1.8% (551, PF 0.38, 17% wins);
  shorts +0.8% (714, PF 1.58).** The side flipped mid-night: 0-8 UTC shorts +2.7% and longs -3.0% (prices fell), 8-13 UTC
  longs +2.6% (120) and shorts -1.0% (361). Best on 100+ new: RSI-2 shorts +1.8% (109, PF 2.3); volume-breakout shorts lost
  (-0.9%, 108). Over the whole tape every family still loses (longs -1.5% on 4,038, shorts -0.9% on 3,933; RSI-2 shorts -0.3%, PF 0.84 on 738).
- **Our lab agrees on the night:** 14 long closes -2.0% each (no wins), 6 short closes +2.0% (PF 2.5). Small, one mood.
- **One Dec 9 report we hadn't noted, and it bears on our shorts (BEAR_SHORT_5M_BOUNCE, 2019-21, 73 coins incl. dead ones): 0 of
  6 arms pass.** Alt shorts lose badly when Bitcoin's 30-day trend is up (-2.4% to -3.4% a trade) and about break even when it
  is down; random shorts in the same down market do nearly as well, so "short alts in a down market" is mostly a bet that alts
  fall, not an edge that pays costs. Best arm (RSI-2 short, down market, +0.56%, 465 trades) fails without its 5 best days.
  Our MD2/G3 is this kind of trade: its 90-day result (G3 +12.6%, PF 1.33, 42 trades) needs the long-history check before any contest use.
- Grok's live paper bot: $492 (was $489), DOT still the only position (+3.8%). Frozen entry/exit candidates: 0 closed (2 watch-only
  flip signals). No new order-flow, Hyperliquid (9 new entries) or meme review; opportunity screen rebuilt, same verdict.
- Ours: 90 days G3 +12.6%, G4 +12.6% (PF 1.35, 49), G5 +8.5% (26). Live since Dec 9: G3/G4 still one loss each; G3 has two shorts open in profit.
- Borrowed nothing: nothing new passes Grok's gate, and the lab is at its 90-strategy cap.

Grok changed: nothing since the last check (newest change-log entry still 5:59 PM Dec 9).

## 2026-12-11 morning: Grok's notes on our lab (passed on by Brandon, checked on our side)
- **Support/resistance (Grok's stock panel):** multi-touch support lost to random entries as a stock strategy and the
  short-at-resistance version lost. Grok calls this unfinished: it used every swing low, not hand-picked, weekly or
  intraday levels, and will test those next. Ours (LV ids) tests 1-hour, 4-hour and daily lines with 2-3+ touches, not weekly or hand-drawn.
- **Reused ids: true for test rows, not for lab strategies.** No lab strategy changed its rules under the same id since
  Dec 9 (0 of 156). But in the 90-day test table, a candidate that didn't join frees its id and a later run gives it to a
  different rule (28 ids since Dec 10, e.g. N121009 and R121003). So a jump in a test row from one day to the next can
  be a different rule. Fixed the same day (Brandon left it to Claude): a run now skips every id tested earlier that day.
- **LV11: both claims are right, on different tests.** 2 years: +7.8% per 6 months, beat random entries (-16%). Last 90 days:
  -13.8% on 35 trades (PF 0.44, -0.39% a trade), worse per trade than our random-entry control (PF 0.63, -0.12% a trade).
  The 2-year edge check and deep check decide it; no change.
- **Contest: $428.85 at 9 AM ET (from $500).** The SUSHI stop (Dec 10, 6:00 PM ET) sold 6.4% below entry against a 4% stop:
  the price fell fast right at 6 PM (AAVE stopped the same minute) and the stop check sells at the bid, which was 2.4% under the
  stop. The other 6 stop sales filled within 0.6% of their stops. That's how the stop is designed to work (like a real order in a fast market). No change: the contest bot is Brandon's call.
- **Stop fills in our lab tests are close to real (checked after the SUSHI case; Grok's 7 AM audit now checks the same in its lab).**
  Our 90-day test already fills a stop at the worse price when a 5-minute candle opens past it. Our live lab's 59 stop
  sales so far filled on average 0.21% past the stop (worst 0.85%, none over 1%), in line with the costs the tests charge.
  The one gap: a crash inside a single 5-minute candle fills at the stop in tests. Rare so far; no change.
- **Our big-moves study is up to date:** its learn/check cut moves forward with each run. The one stuck at Dec 8 is Grok's.

## Claude review 2026-12-11 (evening)
- Borrowed one idea: G7, "Bitcoin leads alts" (Grok's order-flow rule still collecting: +0.17% at 15 minutes, t 2.7, 23
  windows), as our own family btc_lead. Borrowed ideas: 3 of 88 active (G5, G6, G7).
- Used Grok's crash-basket finding (the bounce is given back between 24 and 48 hours) for our new selling-climax family
  (CP1, CP2: held at most 24 hours) and for a third of new flush-bounce ideas.
- This run had no access to grok-lab-feed (the scheduled task wasn't given that repository), so it used the summaries above.

## Feed check 2026-12-11 night (9:15 PM ET)
- **Grok's tape: 9,293 closed (1,322 new, 657 coin-hours), -0.2% a trade (PF 0.88). Longs flat (506, PF 1.00); shorts -0.4%
  (816, PF 0.79).** Prices rose today: shorts opened Dec 11 lost -2.2% each (401, PF 0.13, mostly stops), while shorts opened
  Dec 9-10 closed +1.4% (415, PF 2.4). Longs when the trend was up +1.1% (105, PF 1.5); shorts when it was down -1.4%
  (166, PF 0.32). Over the whole tape every family with 100+ closes still loses (longs -1.3% on 4,544, shorts -0.8% on 4,749).
- **Our lab, same hours:** 23 long closes -1.7% each (PF 0.26), 16 short closes -0.3% (PF 0.80). Both labs: today's new
  shorts lost; our longs did worse than Grok's. Small, one day.
- **Both labs now agree "Bitcoin leads alts" doesn't pay after costs.** Grok's live rule (1-minute version) reached 291 events:
  -0.12% a trade at 15 minutes (t -3.3), -0.15% at 1 hour, only a little better than random entries (-0.15% / -0.21%). The
  +0.17% (t 2.7, 23 windows) that G7 was borrowed on was the Dec 9 reading. Our G7 (30-minute version), 90-day test: -9.9% on
  161 trades, PF 0.73 (+0.29% a trade before costs, -0.11% after). G7 stays active for its own checks; its description now says
  this. For the strategy-inventor review: about 1 in 7 of the daily job's new ideas still try the btc_lead family.
  Grok's other order-flow rules: no edge, except two still collecting (market-wide liquidation fade, 16 events in one window;
  extreme funding + rising open interest, 23 events, negative so far).
- **New Dec 11 report (STP_FULL, a 4-hour alt short with an "alts bleeding vs Bitcoin" gate): a near-miss, not a pass.**
  Gated: +5.2% a trade in 2024-25 (91 trades, PF 2.3) but -1.0% in 2019-23 and -0.9% in 2019-21; fails the multiple-testing
  check. It paid only in years when alts fell outright (2022, 2025, 2026); the relative "bleeding" label is on 63% of days and
  doesn't pick those years out. A confirmation-candle version failed. Same lesson as Grok's bear-market shorts and our MD2:
  alt shorts pay when alts actually fall. Grok's next idea is an absolute alt-basket downtrend label; we have no such filter
  either (an idea for our own review, not borrowed: nothing passed).
- Grok's live paper bot: $488 (was $492); DOT closed on its time limit at 5 PM ET, +0.4% (it was +3.8% this morning). No open
  positions. Entry/exit candidates: still 0 closed. Copy-wallet review (meme coins): copying still loses (-0.28% a trade, PF
  0.28 on 1,060), no new rule. 15 new Hyperliquid top-trader entries.
- Borrowed nothing: nothing new passes Grok's gate, and the lab is at its 90-strategy cap. Changed only G7's description.

Grok changed: nothing since the last check (newest change-log entry still 5:59 PM Dec 9).

## Feed check 2026-12-12 morning (8:15 AM ET)
- **Grok's tape: 10,293 closed (1,000 new, 455 coin-hours), -1.1% a trade (PF 0.43). Longs -1.1% (501, PF 0.44, 21% wins);
  shorts -1.2% (499, PF 0.42).** A whipsaw night: 672 of 1,000 hit their stop. Longs closing 0-4 UTC made +2.8% (43) while
  shorts lost -3.0% (75); after 4 UTC longs lost (-1.9% between 8 and 12 UTC, 208) and shorts about broke even. Trades opened
  today lost on both sides (longs -1.7% on 351, shorts -2.0% on 231). Longs on coins already trending down +0.8% (40, PF 1.55):
  too few to mean anything. Whole tape: every family with 100+ closes still loses (longs -1.3% on 5,045, shorts -0.8% on 5,248).
- **Our lab, same hours: shorts lost too, longs didn't.** 5 short closes -2.2% each (no wins; two ZEC shorts stopped at -4.2%),
  13 long closes +1.1% (PF 2.5). But 3 of the 7 trailing-stop winners were our random-entry controls (Y, L7 on ZEC and AVAX),
  so the long gain was ZEC/ENA running up, not better entries. Small, one night.
- Nothing else new: no new backtest report (newest still STP_FULL, Dec 11), order-flow rules unchanged since the Dec 11 review
  (liquidation fade still 16 events in one window; funding + rising open interest 23 events, -0.16% at 15 min). 6 new
  Hyperliquid top-trader entries, all shorts (BTC 3, ZEC 2, XRP 1). Grok's live paper bot: $488, flat, no positions and no
  trades since DOT closed Dec 11. Entry/exit candidates: still 0 closed. Meme-wallet review unchanged. No new notes about our lab.
- Our borrowed ideas live: G5, G6, G7 no trades yet. Borrowed nothing: nothing new passes Grok's gate, and the lab is at its
  90-strategy cap.

Grok changed: nothing since the last check (newest change-log entry still 5:59 PM Dec 9).

## Feed check 2026-12-12 morning, second look (11:45 AM ET, Brandon asked)
- **Two new reports, both fail.** ALTSTATE_FC (the absolute alt-basket downtrend label Grok queued on Dec 11): 0 of 7 labels
  call the alt basket's next 7 or 30 days better than the base rate, and its kill rule fired: inside every "alts falling" state the
  4-hour alt short lost in 2019-23 (-0.6% to -1.6% a trade) and did worse than random shorts in the same state. It paid only in
  2024-25 (+5.1% to +9.2%, 54-91 trades). Grok's reading: the short needs "alts bleed slowly while Bitcoin is firm, no squeezes"
  (2025-26), which no trend label spots in advance. Same lesson as MD2/G3 and BEAR_SHORT_5M_BOUNCE: no alt short is ready for the contest.
- VWAP_RECLAIM (wait for price to reclaim a VWAP anchored at the drop-bounce signal): killed, a design slip Grok owns: the
  anchor sat on the entry price, so it "reclaimed" within 10 minutes on ~100% of signals and changed nothing (+0.08% vs entering
  at once, t 0.4). It also re-confirms the raw bounce: +1.1% a signal net in 2024-25, about 0 in 2022-23, +0.8% in 2019-21.
- **For our own review (not borrowed: nothing passed):** Grok's next alt-short rescue is to short only coins with a big token
  unlock (1%+ of supply) due within 30 days. Token unlocks are our side of the research split, and our lab has no unlock
  strategy or data yet (0 of 201 strategies mention one). An idea for the strategy-inventor review.
- **Grok's tape: 10,785 closed (492 new, 230 coin-hours), -0.5% a trade (PF 0.63). Longs -0.3% (173, PF 0.78); shorts -0.6%
  (319, PF 0.55).** Shorts opened today lost almost all (-1.7%, 170, PF 0.04, 6% wins) as prices rose 12-16 UTC.
- **Our lab, same hours, agrees on shorts:** 10 short closes -3.5% each (no wins; BTC/ETH shorts stopped as Bitcoin rose),
  5 long closes +1.1% (4 wins). Both labs: today's new shorts were crushed. Small, one morning.
- Otherwise: Grok's live paper bot still $488 with no positions or trades; first closed watch-only entry/exit candidate (a
  bear-trend pullback short, 1 trade); no new Hyperliquid entries, order-flow review or notes about our lab. G5-G7: no live
  trades yet. Borrowed nothing; the lab stays at its 90-strategy cap.

Grok changed: nothing since the last check (newest change-log entry still 5:59 PM Dec 9).

Last checked: grok-lab-feed manifest updated_at 2026-12-12T16:33:53Z (2026-12-12 11:33 AM ET).
