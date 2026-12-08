# vol_squeeze_fundskip__fixed_2_5r  —  FAIL

- Title: Squeeze breakout, skip when funding is extreme positive + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: hyperliquid-funding
- Champion: False
- Notes: Champion squeeze entry, skipped when funding is in the top decile of the coin's own 30 days (crowded longs). Free Hyperliquid data.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.7321664276517226 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 1040 |
| Win rate | 28.9% |
| Avg return / trade (after costs) | -0.8% |
| Median return | -2.9% |
| Profit factor | 0.73 |
| Expectancy | -0.8% |
| Median hold (hours) | 21.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 254 | 29.1% | -0.6% | 0.77 |
| 2023-12-31 | 2024-12-31 | 380 | 25.5% | -1.3% | 0.61 |
| 2024-12-31 | 2025-12-05 | 406 | 32.0% | -0.4% | 0.85 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 629 |
| Win rate | 40.7% |
| Avg return / trade (after costs) | 1.8% |
| Median return | -2.4% |
| Profit factor | 1.76 |
| Expectancy | 1.8% |
| Median hold (hours) | 22.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
