# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 10, 09:45 AM ET_

| | |
|---|---|
| **Total value** | **$462.42** (-7.5% vs $500.00 start) |
| Vault (locked profit) | $2.88 |
| Trading money | $459.55 (stops opening trades if total value falls to $250.00) |
| Cash | $87.78 |
| Closed trades | 8 (2 wins, 25% win rate), net -$37.84 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| AAVE/USD | 93.2932 | 94.705 | +1.5% | 89.5615 | Dec 10 01:15 AM |
| SUSHI/USD | 0.133033 | 0.13185 | -0.9% | 0.127712 | Dec 10 09:00 AM |

## Last 15 closed trades

| Closed | Coin | Result | Why it closed | Held |
|---|---|---|---|---|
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
  x-axis ["12/07 13h", "12/07 14h", "12/07 16h", "12/07 17h", "12/07 19h", "12/07 21h", "12/07 23h", "12/08 00h", "12/08 02h", "12/08 04h", "12/08 06h", "12/08 07h", "12/08 09h", "12/08 11h", "12/08 13h", "12/08 14h", "12/08 16h", "12/08 18h", "12/08 20h", "12/08 21h", "12/08 23h", "12/09 01h", "12/09 03h", "12/09 04h", "12/09 06h", "12/09 08h", "12/09 10h", "12/09 11h", "12/09 13h", "12/09 15h", "12/09 17h", "12/09 18h", "12/09 20h", "12/09 22h", "12/10 00h", "12/10 01h", "12/10 03h", "12/10 05h", "12/10 07h", "12/10 08h"]
  y-axis "USD" 453 --> 510
  line [497.14, 497.14, 497.14, 496.87, 494.71, 494.71, 488.97, 485.63, 492.83, 492.87, 496.53, 491.70, 488.80, 481.88, 483.94, 478.26, 478.36, 475.96, 475.79, 472.75, 472.93, 474.15, 473.05, 467.86, 470.77, 476.03, 481.75, 476.01, 472.27, 463.76, 463.66, 466.10, 462.09, 463.02, 476.49, 469.07, 467.91, 462.78, 464.70, 464.09]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
