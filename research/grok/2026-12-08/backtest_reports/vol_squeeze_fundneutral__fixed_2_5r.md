# vol_squeeze_fundneutral__fixed_2_5r  —  FAIL

- Title: Squeeze breakout, only when funding is negative/neutral + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: hyperliquid-funding
- Champion: False
- Notes: Champion squeeze entry, only when funding is at or below the coin's own 30-day median. Free Hyperliquid data.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.7063482834812973 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 518 |
| Win rate | 29.3% |
| Avg return / trade (after costs) | -0.8% |
| Median return | -2.7% |
| Profit factor | 0.71 |
| Expectancy | -0.8% |
| Median hold (hours) | 22.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 149 | 25.5% | -0.6% | 0.74 |
| 2023-12-31 | 2024-12-31 | 172 | 27.3% | -1.5% | 0.58 |
| 2024-12-31 | 2025-12-05 | 197 | 34.0% | -0.5% | 0.82 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 479 |
| Win rate | 41.5% |
| Avg return / trade (after costs) | 2.0% |
| Median return | -2.4% |
| Profit factor | 1.86 |
| Expectancy | 2.0% |
| Median hold (hours) | 21.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
