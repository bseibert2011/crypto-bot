# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 10, 03:15 AM ET_

| | |
|---|---|
| **Total value** | **$466.39** (-6.7% vs $500.00 start) |
| Vault (locked profit) | $2.88 |
| Trading money | $463.52 (stops opening trades if total value falls to $250.00) |
| Cash | $93.81 |
| Closed trades | 7 (2 wins, 29% win rate), net -$28.96 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| AAVE/USD | 93.2932 | 92.515 | -0.8% | 89.5615 | Dec 10 01:15 AM |
| GRT/USD | 0.0154544 | 0.0152765 | -1.2% | 0.0148363 | Dec 10 02:45 AM |

## Last 15 closed trades

| Closed | Coin | Result | Why it closed | Held |
|---|---|---|---|---|
| Dec 10 02:15 AM | SHIB/USD | $0.39 (+0.2%) | time | 24.0h |
| Dec 10 12:48 AM | SUSHI/USD | $5.36 (+2.9%) | trail | 8.6h |
| Dec 09 02:08 PM | ONDO/USD | -$8.71 (-4.6%) | stop | 10.6h |
| Dec 09 03:00 AM | BCH/USD | -$3.33 (-1.7%) | time | 24.0h |
| Dec 08 05:01 PM | TRUMP/USD | -$9.90 (-5.1%) | stop | 3.8h |
| Dec 08 09:47 AM | TRUMP/USD | -$9.22 (-4.7%) | stop | 12.3h |
| Dec 08 03:00 AM | PEPE/USD | -$3.55 (-1.8%) | time | 24.1h |

## Total value over time

```mermaid
xychart-beta
  x-axis ["12/07 16h", "12/07 17h", "12/07 19h", "12/07 20h", "12/07 22h", "12/07 23h", "12/08 01h", "12/08 02h", "12/08 04h", "12/08 05h", "12/08 07h", "12/08 08h", "12/08 10h", "12/08 11h", "12/08 13h", "12/08 14h", "12/08 16h", "12/08 17h", "12/08 19h", "12/08 20h", "12/08 22h", "12/08 23h", "12/09 01h", "12/09 02h", "12/09 04h", "12/09 05h", "12/09 07h", "12/09 08h", "12/09 10h", "12/09 11h", "12/09 13h", "12/09 14h", "12/09 16h", "12/09 17h", "12/09 19h", "12/09 20h", "12/09 22h", "12/09 23h", "12/10 01h", "12/10 02h"]
  y-axis "USD" 452 --> 510
  line [497.68, 496.87, 495.25, 494.17, 489.72, 487.18, 489.79, 491.17, 492.87, 492.88, 494.84, 490.98, 482.45, 482.12, 484.98, 478.26, 480.19, 476.17, 476.41, 474.80, 471.58, 473.56, 474.15, 474.89, 470.84, 471.05, 470.27, 477.31, 480.35, 476.01, 471.13, 464.34, 464.68, 465.37, 465.45, 461.15, 463.02, 476.94, 469.57, 470.34]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
