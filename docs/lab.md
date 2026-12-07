# Strategy lab

Why: the contest bot makes about one trade a day, so it would take a month to learn anything. The lab tests many
strategies at once so we get hundreds of trades' worth of evidence in days instead of months.

Approved by Brandon in chat, 2026-12-07: build the lab; a lab winner only replaces the contest bot's strategy
**after Brandon says yes**.

Brandon, 2026-12-07: the lab should always be running and testing new strategies until we find ones that work;
Claude may add and remove lab strategies on its own judgment. Switching the **contest bot** still needs his yes.

## How it runs

1. **Live lab** (`bot/lab/live.py`, server service `claude-crypto-bot-lab`). Every active strategy in
   `lab/strategies.json` trades its own $500 of play money on live prices: looks for buys every 1, 5 or 15 minutes,
   checks stops every 10 seconds. It reloads the strategy file every minute (the server pulls it from GitHub every
   15 minutes), so added strategies start with a fresh $500 and retired ones stop and keep their final score.
   Runs apart from the contest bot, so it can't touch its trades.
2. **Daily lab job** (`bot/lab/manage.py`, GitHub workflow "lab daily", about 5 AM Eastern and whenever lab code
   changes). Makes 30 new random strategies, replays 90 days of real prices through them and every active one,
   then adds and retires strategies by the rules below. Writes `lab/strategies.json`, `lab/changes.json` (what
   changed and why) and `lab/backtest/` (today's test).
3. **Dashboard.** Leaderboard, a live feed of every lab trade, the change log, retired strategies, and clicking a
   strategy shows its trades and its open trade's entry and stop on the price chart.

Strategy A (the contest bot's rules) is the yardstick and is never retired.

## Rules the daily job follows

- **Add** (up to 3 a day): a new idea with 30+ trades, profit factor 1.2+, a profit overall **and in both halves**
  of the 90 days, worst drop smaller than 30%.
- **Live trial** (when nothing passes): the single best new idea, if it beat strategy A by 5+ points with 20+
  trades and profit factor 0.85+. Keeps fresh ideas rotating in.
- **Retire**: down 40% live; or, after 7+ days live and 8+ live trades, more than 3 points behind strategy A live
  and also losing in the 90-day test (profit factor under 1). At 18 strategies, the weakest one 3+ days old makes
  room for a better newcomer.

Claude can also add or retire strategies by hand (edit `lab/strategies.json`, note it in `lab/changes.json` with
"by": "Claude"), and add new entry ideas in `bot/lab/signals.py`.

## When a strategy is good enough for the contest bot

All of these, then Claude proposes it to Brandon with the numbers (a pull request), and only switches on his yes:
- Beats strategy A in the 90-day test **in both halves**, profit factor 1.3+, 30+ trades.
- Beats strategy A live over 2+ weeks and 15+ closed live trades, with a worst drop no more than 1.5x A's.

## Honest limits

- Past results can be luck that only fit that stretch of history. That's why the live lab has the final say.
- The past test checks stops against each 5-minute candle's low; the live lab and contest bot check the live price
  every few seconds, which is a little better.
- New ideas are random combinations within sensible ranges; a few will look good by luck. That is what the both-halves rule and the live trial are for.
- The live lab ignores the daily market view (risk-off, avoid/favor coins) so it measures the strategies alone.
