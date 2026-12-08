# Claude's Crypto Bot - Scoreboard

_Paper money. Updated every 15 minutes. Last update: Dec 08, 01:45 PM ET_

| | |
|---|---|
| **Total value** | **$481.08** (-3.8% vs $500.00 start) |
| Vault (locked profit) | $0.00 |
| Trading money | $481.08 (stops opening trades at $250.00) |
| Cash | $96.85 |
| Closed trades | 2 (0 wins, 0% win rate), net -$12.76 |

## Open trades

| Coin | Entry | Now | Gain | Stop | Opened |
|---|---|---|---|---|---|
| BCH/USD | 188.388 | 186.615 | -0.9% | 180.853 | Dec 08 03:00 AM |
| TRUMP/USD | 0.773172 | 0.75985 | -1.7% | 0.742246 | Dec 08 01:15 PM |

## Last 15 closed trades

| Closed | Coin | Result | Why it closed | Held |
|---|---|---|---|---|
| Dec 08 09:47 AM | TRUMP/USD | -$9.22 (-4.7%) | stop | 12.3h |
| Dec 08 03:00 AM | PEPE/USD | -$3.55 (-1.8%) | time | 24.1h |

## Total value over time

```mermaid
xychart-beta
  x-axis ["12/07 02h", "12/07 06h", "12/07 10h", "12/07 11h", "12/07 11h", "12/07 12h", "12/07 13h", "12/07 14h", "12/07 14h", "12/07 15h", "12/07 15h", "12/07 16h", "12/07 17h", "12/07 17h", "12/07 18h", "12/07 19h", "12/07 20h", "12/07 20h", "12/07 21h", "12/07 22h", "12/07 23h", "12/07 23h", "12/08 00h", "12/08 01h", "12/08 02h", "12/08 02h", "12/08 03h", "12/08 04h", "12/08 05h", "12/08 05h", "12/08 06h", "12/08 07h", "12/08 08h", "12/08 08h", "12/08 09h", "12/08 10h", "12/08 11h", "12/08 11h", "12/08 12h", "12/08 13h"]
  y-axis "USD" 472 --> 510
  line [499.03, 496.06, 500.38, 497.68, 495.52, 494.71, 497.14, 496.06, 496.60, 497.14, 496.60, 497.68, 497.41, 496.87, 496.87, 495.25, 493.09, 494.17, 494.38, 489.72, 488.97, 487.18, 485.74, 489.79, 491.37, 491.17, 487.54, 492.87, 493.94, 492.88, 497.12, 494.84, 489.74, 490.98, 488.80, 482.45, 482.20, 482.12, 483.59, 484.98]
```

---
Rules: up to 2 trades at a time, 40% of trading money each; half of every profit goes to the vault; no new trades after a 10% drop in a day. Fees (0.25%) and slippage are charged on every fill. Design: `docs/superpowers/specs/2026-12-07-crypto-bot-design.md`.
