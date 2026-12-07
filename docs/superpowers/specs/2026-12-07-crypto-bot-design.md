# Claude Crypto Bot — Design

Approved by Brandon in chat, 2026-12-06 ("sounds good"; then: no extra Alpaca account,
use Alpaca's data to keep it fair with Grok).

## Why
A head-to-head with Grok's $500 paper crypto bot. Brandon wants bigger gains than the
stock/options side, accepts bigger losses, and wants the bot to learn over time, especially
when to exit, to cut losers early and let winners run. Don't be too conservative.

## Rules Brandon set
- Start with $500 of paper money.
- Reinvest only 50% of realized profit; the other 50% goes to a vault that is never traded.

## Rules Claude set (my calls)
- Trading floor $250: no new trades once tradable money (equity minus vault) is at or below $250.
- Up to 2 positions at once, each up to 40% of tradable money.
- Daily halt: no new trades for the rest of the day (Eastern) once tradable money is 10% below where the day started.
- Style: momentum breakouts on Alpaca USD crypto pairs, meme coins included: close above
  the 20-bar 15-minute high on at least 2x average volume, 1-hour trend up (close > 50 EMA),
  and Bitcoin not down more than 3% over 4 hours.
- Exits: a starting stop of 2x ATR (between 4% and 12% below entry). Once a trade is up
  1.5x its starting risk, a trailing stop follows the high, and loosens as the gain grows
  (3x ATR, 4x after +10%, 5x after +25%) so big runners can keep running. Time stop: out
  after 24h if it hasn't gained 2%. Same-coin cooldown of 2h after a loss.
- Learning: every trade logs how far it went up (MFE), how far down (MAE) and why it closed.
  A weekly Claude review adjusts settings within config/bounds.json: small changes (<= 20%
  of a setting, and only after 20+ closed trades) go straight in; bigger ones go to Brandon
  as a pull request. A daily Claude check can set "risk_off" or avoid/favor coins via
  config/market_view.json.

## Fairness and realism
- No Alpaca account: the bot keeps its own books using Alpaca's free crypto prices (same
  prices Grok's bot sees). Buys fill at the ask plus 0.1%, sells at the bid minus 0.1% (or at
  the stop/bar open if price gapped through), with a 0.25% fee each side.
- Runs every 15 minutes on GitHub Actions, so stops are checked against each 15-minute bar's
  low, not intra-bar ticks.

## Visibility
README.md is a scoreboard rebuilt every run: total value vs $500, vault, open trades,
recent closed trades, win rate, equity chart.

## Non-goals
No real money. No connection to Brandon's Alpaca accounts. Never touches the options bot.

## Addendum 2026-12-07: strategy lab
Brandon: one trade a day is too little data; test many strategies on live data like Grok's strategies lab; asked why
decisions are only every 15 minutes. Agreed: stops checked every 5 seconds; a strategy lab (docs/lab.md) with a
past-price test and a live lab, including the contest rules checked every 1 and 5 minutes; a lab winner replaces
the contest strategy only after Brandon says yes.
