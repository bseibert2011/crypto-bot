# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 11, 07:45 PM ET_

| | |
|---|---|
| **Total value** | **$432.52** (-13.5% vs $500.00 start) |
| Vault (locked profit) | $2.88 |
| Trading money | $429.65 (stops opening trades if total value falls to $250.00) |
| Cash | $86.15 |
| Closed trades | 11 (2 wins, 18% win rate), net -$67.85 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| YFI/USD | 1410.28 | 1416.71 | +0.5% | 1353.87 | Dec 11 06:00 AM |
| POL/USD | 0.0623122 | 0.062475 | +0.3% | 0.0598198 | Dec 11 06:45 AM |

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
  x-axis ["12/07 17h", "12/07 19h", "12/07 22h", "12/08 00h", "12/08 03h", "12/08 05h", "12/08 08h", "12/08 10h", "12/08 13h", "12/08 15h", "12/08 18h", "12/08 20h", "12/08 23h", "12/09 01h", "12/09 04h", "12/09 06h", "12/09 09h", "12/09 11h", "12/09 14h", "12/09 16h", "12/09 19h", "12/09 21h", "12/10 00h", "12/10 02h", "12/10 05h", "12/10 07h", "12/10 10h", "12/10 12h", "12/10 15h", "12/10 17h", "12/10 20h", "12/10 22h", "12/11 01h", "12/11 03h", "12/11 06h", "12/11 08h", "12/11 11h", "12/11 13h", "12/11 16h", "12/11 18h"]
  y-axis "USD" 421 --> 510
  line [496.60, 493.63, 489.72, 485.63, 488.46, 492.88, 489.83, 482.64, 484.98, 478.15, 475.96, 474.80, 472.73, 473.27, 470.84, 470.09, 476.31, 476.01, 463.76, 463.72, 465.45, 461.25, 473.28, 470.34, 462.78, 466.57, 459.47, 458.51, 457.38, 448.16, 439.05, 437.65, 434.84, 432.15, 431.29, 430.07, 429.22, 432.15, 432.49, 432.73]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
