# Strategy lab

Why: the contest bot makes about one trade a day, so it would take a month to learn anything. The lab tests many
strategies at once so we get hundreds of trades' worth of evidence in days instead of months.

Approved by Brandon in chat, 2026-12-07: build the lab; a lab winner only replaces the contest bot's strategy
**after Brandon says yes**.

## Two parts

1. **Past-price test** (`bot/lab/backtest.py`, GitHub workflow "lab backtest"). Replays the last 90 days of real
   Alpaca prices in 5-minute steps through every strategy. Runs every Sunday morning and on demand.
   Results: `lab/backtest/README.md` (table), `results.json`, `trades.json`.
2. **Live lab** (`bot/lab/live.py`, server service `claude-crypto-bot-lab`). Every strategy trades its own $500 of
   play money on live prices: looks for buys every 1, 5 or 15 minutes depending on the strategy, checks stops every
   10 seconds. Runs apart from the contest bot, so it can't touch its trades. Results on the dashboard and in
   `lab/live-summary.json` / `lab/live-trades.csv` (saved to GitHub with the contest bot's books).

Strategies are listed in `bot/lab/variants.py`, each with a one-line description. All follow the contest bot's
house rules (2 trades at a time, 40% each, half of profits to the vault, $250 floor, 10% daily pause, same fees and
slippage). Strategy A is the contest bot's own rules, the yardstick.

## How a strategy earns a switch

All of these, then Claude proposes it to Brandon with the numbers (a pull request), and only switches on his yes:
- Beats strategy A in the past-price test **in both halves** of the period (one lucky stretch doesn't count).
- Profit factor above 1.3 and at least 30 closed trades in the past test.
- Then beats strategy A in the live lab over at least 2 weeks and 15+ closed live trades, with a worst drop no
  more than 1.5x A's.

## Honest limits

- Past results can be luck that only fit that stretch of history. That's why the live lab has the final say.
- The past test checks stops against each 5-minute candle's low; the live lab and contest bot check the live price
  every few seconds, which is a little better.
- The live lab ignores the daily market view (risk-off, avoid/favor coins) so it measures the strategies alone.
