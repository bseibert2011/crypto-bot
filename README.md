# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 09, 03:30 AM ET_

| | |
|---|---|
| **Total value** | **$472.30** (-5.5% vs $500.00 start) |
| Vault (locked profit) | $0.00 |
| Trading money | $472.30 (stops opening trades at $250.00) |
| Cash | $94.67 |
| Closed trades | 4 (0 wins, 0% win rate), net -$26.00 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| SHIB/USD | 3.3033e-06 | 3.295e-06 | -0.3% | 3.17117e-06 | Dec 09 02:15 AM |
| ONDO/USD | 0.234324 | 0.233975 | -0.1% | 0.224951 | Dec 09 03:30 AM |

## Last 15 closed trades

| Closed | Coin | Result | Why it closed | Held |
|---|---|---|---|---|
| Dec 09 03:00 AM | BCH/USD | -$3.33 (-1.7%) | time | 24.0h |
| Dec 08 05:01 PM | TRUMP/USD | -$9.90 (-5.1%) | stop | 3.8h |
| Dec 08 09:47 AM | TRUMP/USD | -$9.22 (-4.7%) | stop | 12.3h |
| Dec 08 03:00 AM | PEPE/USD | -$3.55 (-1.8%) | time | 24.1h |

## Total value over time

```mermaid
xychart-beta
  x-axis ["12/07 13h", "12/07 14h", "12/07 14h", "12/07 15h", "12/07 16h", "12/07 17h", "12/07 18h", "12/07 19h", "12/07 20h", "12/07 21h", "12/07 22h", "12/07 23h", "12/08 00h", "12/08 01h", "12/08 02h", "12/08 03h", "12/08 04h", "12/08 05h", "12/08 06h", "12/08 07h", "12/08 08h", "12/08 09h", "12/08 10h", "12/08 11h", "12/08 12h", "12/08 13h", "12/08 14h", "12/08 15h", "12/08 16h", "12/08 17h", "12/08 18h", "12/08 19h", "12/08 20h", "12/08 21h", "12/08 22h", "12/08 23h", "12/09 00h", "12/09 01h", "12/09 02h", "12/09 03h"]
  y-axis "USD" 462 --> 510
  line [494.98, 496.06, 497.14, 496.60, 497.68, 496.60, 496.06, 495.25, 494.17, 494.71, 489.72, 486.65, 487.48, 489.79, 491.34, 488.46, 492.87, 494.87, 495.83, 494.84, 489.83, 489.97, 482.45, 481.88, 482.55, 484.98, 478.17, 479.97, 480.19, 476.12, 475.96, 476.41, 475.63, 474.23, 471.58, 472.73, 473.34, 474.15, 474.33, 473.05]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
