# vol_squeeze_oirise__fixed_2_5r  —  FAIL

- Title: Squeeze breakout confirmed by rising open interest (forward-only) + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: hyperliquid-oi
- Champion: False
- Notes: Champion squeeze entry, only when Hyperliquid open interest is up over 6h. No OI history exists on Hyperliquid, so this is forward-only until enough is collected.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — not_testable: no open-interest history exists (Hyperliquid has none); forward-only shadow, collector archiving OI; too_few_oos_trades n=0 < 50; profit_factor_below_gate pf=None < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 0 |
| Win rate | — |
| Avg return / trade (after costs) | — |
| Median return | — |
| Profit factor | — |
| Expectancy | — |
| Median hold (hours) | — |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 0 | — | — | — |
| 2023-12-31 | 2024-12-31 | 0 | — | — | — |
| 2024-12-31 | 2025-12-05 | 0 | — | — | — |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 0 |
| Win rate | — |
| Avg return / trade (after costs) | — |
| Median return | — |
| Profit factor | — |
| Expectancy | — |
| Median hold (hours) | — |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
