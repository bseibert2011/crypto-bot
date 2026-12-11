# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 11, 12:45 AM ET_

| | |
|---|---|
| **Total value** | **$436.71** (-12.7% vs $500.00 start) |
| Vault (locked profit) | $2.88 |
| Trading money | $433.84 (stops opening trades if total value falls to $250.00) |
| Cash | $262.78 |
| Closed trades | 10 (2 wins, 20% win rate), net -$59.16 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| PEPE/USD | 3.73373e-06 | 3.655e-06 | -2.1% | 3.58438e-06 | Dec 10 08:00 PM |

## Last 15 closed trades

| Closed | Coin | Result | Why it closed | Held |
|---|---|---|---|---|
| Dec 10 06:00 PM | SUSHI/USD | -$12.73 (-6.9%) | stop | 9.0h |
| Dec 10 06:00 PM | AAVE/USD | -$8.60 (-4.6%) | stop | 16.8h |
| Dec 10 08:31 AM | GRT/USD | -$8.87 (-4.7%) | stop | 5.8h |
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
  x-axis ["12/07 17h", "12/07 19h", "12/07 21h", "12/07 23h", "12/08 01h", "12/08 03h", "12/08 05h", "12/08 07h", "12/08 09h", "12/08 11h", "12/08 13h", "12/08 15h", "12/08 17h", "12/08 19h", "12/08 21h", "12/08 23h", "12/09 01h", "12/09 03h", "12/09 05h", "12/09 07h", "12/09 09h", "12/09 11h", "12/09 13h", "12/09 15h", "12/09 17h", "12/09 19h", "12/09 21h", "12/09 23h", "12/10 01h", "12/10 03h", "12/10 05h", "12/10 07h", "12/10 09h", "12/10 11h", "12/10 13h", "12/10 15h", "12/10 17h", "12/10 19h", "12/10 21h", "12/10 23h"]
  y-axis "USD" 429 --> 510
  line [496.60, 495.25, 494.71, 486.65, 489.79, 488.46, 494.87, 494.84, 489.97, 481.88, 484.98, 479.97, 476.12, 476.41, 474.23, 472.73, 474.15, 473.05, 469.12, 470.27, 476.31, 478.89, 471.13, 463.76, 464.33, 465.45, 459.86, 467.60, 469.57, 466.39, 462.78, 464.63, 460.40, 458.50, 458.50, 457.38, 451.28, 440.84, 437.65, 439.99]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
