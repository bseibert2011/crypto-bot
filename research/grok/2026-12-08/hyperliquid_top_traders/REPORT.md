# HL top-trader study - review 2026-12-07 23:48 EST

**EARLY, SMALL-SAMPLE RESULT.** Only the first batch of traders and a few weeks of market data; treat every pattern here as a hypothesis, not a finding.

15 tracked traders, 76,134 fills (back to 2024-10-27 02:37), 5 reconstructed trades (0 live-tracked).

## 1. Do they make most money shorting? (from their own fills, perps only, net of fees; funding not included)

- **LONG**: realized $19,166,806, fees $51,164, net $19,115,642 (65% of total net)
- **SHORT**: realized $10,472,847, fees $112,804, net $10,360,043 (35% of total net)
- Traders whose short PnL beat their long PnL: **12 of 15**
- Excluding the single biggest long-profit trader (0x15a4f009, long $18,906,398): long $209,245, short $10,387,276

| trader | long net | short net | short share of their net |
|---|---|---|---|
| 0x15a4f009 | $18,906,398 | -$27,233 | -0% |
| 0x6859da14 | $615 | $2,047,164 | 100% |
| 0x8e096995 | $0 | $1,756,738 | 100% |
| 0xfb941d23 | -$20,918 | $1,711,481 | 101% |
| 0xceec4858 | $2,935 | $1,140,761 | 100% |
| 0xb2b7e656 | -$16,244 | $1,046,433 | 102% |
| 0x001a1a5e | $188,537 | $821,345 | 81% |
| 0xba5d9cc8 | $0 | $990,385 | 100% |
| 0xdfe5195e | $0 | $442,482 | 100% |
| 0x404ca203 | $0 | $164,358 | 100% |
| 0xdd97539f | -$18,500 | $172,512 | 112% |
| 0x03ef8f73 | $72,821 | $30,553 | 30% |
| 0x484bc160 | -$0 | $54,204 | 100% |
| 0xc5f033a4 | $0 | $13,345 | 100% |
| 0xc30c7ea9 | $0 | -$4,483 | nan% |

Trade-level (completed trades, trader's own PnL after fees):

| side | trades | win rate | median hold | net PnL | avg follow net/trade* |
|---|---|---|---|---|---|
| long | 4 | 75% | 11.7h | $558 | 1.94% (n=4) |
| short | 1 | 100% | 1.8h | $462 | 0.53% (n=1) |

*follow net = price move in their direction from their entry to their exit, minus 0.09% round-trip taker fees and funding paid; trades held >= 5 min.

- Last 14 days (completed trades): long $314, short $462
- Last 30 days (completed trades): long $558, short $462

Top coins by trade count: BTC (2, $370, 0S/2L), HYPE (1, -$1, 0S/1L), ZEC (1, $189, 0S/1L), ETH (1, $462, 1S/0L)

Leverage of positions open now: avg 10.1x (range 2-40x, 76 positions). Average at live events: short 6.2x

Holding time: median 2.2h, 25th pct 1.8h, 75th pct 21.1h; 0% of trades are shorter than 5 minutes (not copyable with 90s polling).

## 2. What the coin looked like when they entered (winners vs losers, copyable trades >= 5 min)

**SHORTS** - 1 winners / 0 losers (follow net > 0)

not enough trades yet.

**LONGS** - 3 winners / 1 losers (follow net > 0)

not enough trades yet.

## 2b. Entry events (every time one of them opens or adds >= $2k), judged by the next 4 hours

Unit = an opening/adding cluster of fills. Outcome = price move in their direction over the next 4h, minus 0.09% round-trip fees and funding paid. This works even for whales who hold positions for weeks.

| side | entries | with 4h result | win rate | mean net | median net | profit factor | mean 24h move (no fees) |
|---|---|---|---|---|---|---|---|
| short | 384 | 191 | 46% | 0.07% | -0.18% | 1.07 | 1.15% |
| long | 54 | 47 | 47% | -1.38% | -0.49% | 0.37 | -4.24% |

**SHORT entries** - features when the following 4h won vs lost (87 / 104)

| feature at entry | winners (median) | losers (median) | gap in std units |
|---|---|---|---|
| n_opp | 0.00 | 1.00 | -0.57 |
| n_same | 3.00 | 4.00 | -0.47 |
| ret_24h | -2.26% | -1.07% | -0.17 |
| premium | -0.024% | -0.029% | +0.13 |
| ret_15m | -0.01% | -0.10% | +0.09 |
| btc_ret_4h | -0.24% | -0.51% | +0.08 |
| ret_4h | -0.28% | -0.47% | +0.06 |
| btc_ret_1h | -0.03% | -0.01% | -0.02 |
| btc_ret_24h | -1.72% | -1.80% | +0.01 |
| ret_1h | -0.06% | -0.07% | +0.00 |
| funding_hr | 0.001% | 0.001% | +0.00 |

## 3. What happened after they exited (price move in THEIR direction, + = they exited early)

| side | trades | after 1h | after 4h | after 24h | best move within 24h | share that ran >= +3% more |
|---|---|---|---|---|---|---|

(medians; 'best move' is the most favorable price excursion in the 24h after their exit, so it is optimistic.)

## 4. Rules ledger (walk-forward)

Each rule is stamped when proposed and judged only on trades opened AFTER that stamp (need >= 30), vs the same-direction baseline. In-sample numbers below are NOT evidence - they are what the rule was fitted to.

| id | proposed | rule | in-sample n / mean net / win | out-of-sample n | OOS mean net | baseline mean | verdict |
|---|---|---|---|---|---|---|---|
| R001 | 2026-12-07 23:48 EST | short when n_opp <= 0 | 87 / 0.37% / 52% | 0 | n/a | n/a | pending (0/30) |
| R002 | 2026-12-07 23:48 EST | short when btc_ret_24h <= -0.058109 | 63 / 0.68% / 49% | 0 | n/a | n/a | pending (0/30) |

## 5. Tracker state

Live events recorded: 4 since 2026-12-07 23:33. Out-of-sample trades only exist once traders open AND close positions after a rule's timestamp, so verdicts take days.
