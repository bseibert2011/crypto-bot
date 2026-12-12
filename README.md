# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 12, 04:30 AM ET_

| | |
|---|---|
| **Total value** | **$430.37** (-13.9% vs $500.00 start) |
| Vault (locked profit) | $2.88 |
| Trading money | $427.50 (stops opening trades if total value falls to $250.00) |
| Cash | $86.15 |
| Closed trades | 11 (2 wins, 18% win rate), net -$67.85 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| YFI/USD | 1410.28 | 1412.57 | +0.2% | 1353.87 | Dec 11 06:00 AM |
| POL/USD | 0.0623122 | 0.061875 | -0.7% | 0.0598198 | Dec 11 06:45 AM |

## Last 15 closed trades

| Closed | Coin | Result | Why it closed | Held |
|---|---|---|---|---|
| Dec 11 02:33 AM | PEPE/USD | -$8.69 (-5.0%) | stop | 6.6h |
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
  x-axis ["12/07 15h", "12/07 18h", "12/07 21h", "12/07 23h", "12/08 02h", "12/08 05h", "12/08 08h", "12/08 10h", "12/08 13h", "12/08 16h", "12/08 19h", "12/08 21h", "12/09 00h", "12/09 03h", "12/09 06h", "12/09 08h", "12/09 11h", "12/09 14h", "12/09 17h", "12/09 19h", "12/09 22h", "12/10 01h", "12/10 04h", "12/10 06h", "12/10 09h", "12/10 12h", "12/10 15h", "12/10 17h", "12/10 20h", "12/10 23h", "12/11 02h", "12/11 04h", "12/11 07h", "12/11 10h", "12/11 13h", "12/11 15h", "12/11 18h", "12/11 21h", "12/12 00h", "12/12 02h"]
  y-axis "USD" 418 --> 510
  line [496.60, 496.06, 494.17, 487.18, 492.83, 494.87, 489.74, 482.64, 481.37, 480.19, 475.48, 472.75, 473.87, 473.05, 470.31, 477.31, 476.91, 463.76, 463.66, 461.94, 464.93, 469.57, 463.73, 464.55, 463.06, 456.40, 456.96, 448.16, 438.59, 439.99, 435.31, 432.15, 431.02, 426.60, 432.75, 430.88, 432.05, 431.93, 432.20, 430.15]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
