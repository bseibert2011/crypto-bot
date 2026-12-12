# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 12, 11:00 AM ET_

| | |
|---|---|
| **Total value** | **$429.52** (-14.1% vs $500.00 start) |
| Vault (locked profit) | $2.88 |
| Trading money | $426.65 (stops opening trades if total value falls to $250.00) |
| Cash | $84.79 |
| Closed trades | 13 (2 wins, 15% win rate), net -$72.41 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| BTC/USD | 47926.7 | 48077.4 | +0.3% | 46009.7 | Dec 12 08:30 AM |
| SUSHI/USD | 0.12993 | 0.13165 | +1.3% | 0.124733 | Dec 12 09:30 AM |

## Last 15 closed trades

| Closed | Coin | Result | Why it closed | Held |
|---|---|---|---|---|
| Dec 12 06:45 AM | POL/USD | -$3.03 (-1.8%) | time | 24.0h |
| Dec 12 06:00 AM | YFI/USD | -$1.53 (-0.9%) | time | 24.0h |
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
  x-axis ["12/07 14h", "12/07 16h", "12/07 19h", "12/07 22h", "12/08 01h", "12/08 04h", "12/08 07h", "12/08 10h", "12/08 13h", "12/08 16h", "12/08 19h", "12/08 22h", "12/09 01h", "12/09 04h", "12/09 07h", "12/09 10h", "12/09 13h", "12/09 16h", "12/09 19h", "12/09 22h", "12/10 01h", "12/10 04h", "12/10 07h", "12/10 10h", "12/10 13h", "12/10 16h", "12/10 19h", "12/10 22h", "12/11 01h", "12/11 04h", "12/11 07h", "12/11 10h", "12/11 13h", "12/11 16h", "12/11 19h", "12/11 22h", "12/12 01h", "12/12 04h", "12/12 07h", "12/12 10h"]
  y-axis "USD" 418 --> 510
  line [496.06, 497.68, 495.25, 489.72, 489.79, 492.87, 494.84, 482.45, 484.98, 480.19, 476.41, 471.58, 474.15, 470.84, 470.27, 480.35, 471.13, 464.68, 465.45, 463.02, 469.57, 462.41, 464.63, 459.47, 458.50, 455.26, 440.84, 436.25, 434.84, 432.15, 430.63, 426.60, 432.33, 432.49, 433.40, 431.96, 430.72, 431.11, 427.59, 427.92]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
