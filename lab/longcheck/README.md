# The 2-year check

730 days of 15-minute Coinbase prices (2024-12-09 to 2026-12-09), 40 coins, same engine, fees and slippage as the daily 90-day test, split into four 6-month periods. Each period starts fresh with $500 (otherwise the house rules end a strategy for good after one bad stretch). A strategy holds up if, among the periods it traded in (5+ trades; a strategy for one kind of market may sit some out without penalty), it made money in all but at most one, with a profit factor of 1.1+ over the 2 years and 50+ trades (fewer: too few to judge yet, not a fail), and it also made money on average in the periods it wasn't picked on. Nothing goes to the contest bot without passing this.

Unseen = only the periods that don't overlap the 90-day test the strategies were picked on (marked *): the fairest view of how they do on prices they were never chosen for. Shown for information; the holds-up rule is unchanged.

Evidence = the per-trade t-stat over the unseen periods' trades (how sure we are the average trade isn't zero): strong 3+ (what big firms want), fair 2-3, weak under 2. A grade for Brandon, not a pass/fail line.

| Strategy | 90-day test | Average per 6 months | Unseen periods: average / made money | Evidence (unseen t-stat) | Trades | Profit factor | Period 1 | Period 2 | Period 3 | Period 4 | Holds up |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S120734. Momentum +2.7% in 2 candles · 5m | +16.6% | +8.8% | +5.7% / 2 of 3 | weak (0.48) | 357 | 1.17 | -23.4% (100) | +23.0% (94) | +17.4% (80) | +18.3% (83)* | **holds up** |
| S120823. Bounce after a 7% drop · 5m | +8.0% | +6.9% | +14.2% / 2 of 3 | weak (0.84) | 112 | 1.24 | -17.1% (41) | +15.4% (31) | +44.2% (15) | -14.8% (25)* | fails |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | +21.4% | +0.4% | -4.8% / 1 of 3 | none (-1.17) | 526 | 1.0 | -23.1% (169) | -24.6% (132) | +33.4% (113) | +15.8% (112)* | fails |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | +3.0% | -0.8% | -1.1% / 1 of 3 | none (-0.63) | 247 | 0.93 | +4.5% (70) | -6.4% (51) | -1.4% (63) | +0.2% (63)* | fails |
| UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | +0.3% | -1.5% | -2.4% / 1 of 3 | none (-1.99) | 103 | 0.66 | +2.1% (44) | -4.2% (32) | -5.0% (16) | +1.1% (11)* | fails |
| UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% ris | -1.7% | -1.5% | -1.4% / 0 of 3 | none (-1.52) | 93 | 0.61 | -0.8% (41) | -0.6% (19) | -2.9% (28) | -1.7% (5)* | fails |
| UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | +0.6% | -1.5% | -2.3% / 0 of 3 | none (-2.29) | 87 | 0.6 | -2.3% (37) | -2.6% (7) | -1.9% (34) | +0.7% (9)* | fails |
| UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | -1.0% | -1.5% | -1.5% / 1 of 3 | none (-2.08) | 57 | 0.35 | -2.2% (18) | +0.2% (14) | -2.5% (17) | -1.6% (8)* | fails |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | +15.1% | -3.0% | -4.9% / 1 of 3 | none (-0.78) | 170 | 0.91 | -7.9% (50) | -7.0% (38) | +0.1% (34) | +2.9% (48)* | fails |
| G3. Grok exit on our best short: down market, 2.5x target | +10.4% | -5.2% | -1.2% / 1 of 3 | weak (0.12) | 310 | 0.91 | -11.5% (73) | -8.6% (71) | +16.6% (85) | -17.2% (81)* | fails |
| S120708. Volume spike +2.0% on 5.0x volume · 5m | +12.7% | -7.7% | -14.2% / 1 of 3 | none (-1.73) | 384 | 0.85 | -19.6% (104) | +1.3% (96) | -24.4% (89) | +12.0% (95)* | fails |
| UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | -6.8% | -8.5% | -9.2% / 0 of 3 | none (-4.66) | 295 | 0.45 | -6.8% (74) | -8.2% (101) | -12.6% (55) | -6.3% (65)* | fails |
| L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | +12.2% | -8.8% | -14.3% / 0 of 3 | none (-1.62) | 372 | 0.82 | -12.6% (101) | -5.5% (95) | -24.9% (86) | +7.7% (90)* | fails |
| MD1. Contest rules, up market only | +29.4% | -10.3% | -21.6% / 1 of 3 | none (-3.09) | 462 | 0.83 | -35.5% (164) | +2.6% (86) | -31.8% (89) | +23.6% (123)* | fails |
| TD2. Short: daily downtrend, new 20-day low | +15.1% | -13.0% | -16.3% / 1 of 3 | none (-2.07) | 247 | 0.76 | -28.9% (53) | -29.0% (57) | +9.2% (74) | -3.3% (63)* | fails |
| M. Big breakouts | +14.1% | -13.3% | -21.1% / 1 of 3 | none (-2.23) | 503 | 0.83 | -41.9% (149) | +5.0% (127) | -26.4% (107) | +9.9% (120)* | fails |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | +24.3% | -15.6% | -22.9% / 1 of 3 | none (-2.76) | 663 | 0.83 | -43.5% (183) | -25.4% (164) | +0.2% (159) | +6.4% (157)* | fails |
| S120720. Volume spike +2.4% on 3.2x volume · 5m | +12.3% | -26.3% | -29.5% / 0 of 3 | none (-2.17) | 526 | 0.71 | -38.6% (145) | -23.2% (140) | -26.5% (108) | -16.8% (133)* | fails |
| A. Current bot | -6.2% | -43.5% | -47.8% / 0 of 3 | none (-5.5) | 1338 | 0.66 | -50.2% (258) | -42.9% (414) | -50.1% (261) | -30.8% (405)* | fails |
| Y. Random entries (control) | -38.8% | -43.7% | -51.6% / 0 of 3 | none (-7.62) | 2298 | 0.67 | -50.2% (584) | -46.7% (551) | -58.0% (580) | -19.8% (583)* | fails |
| Z. Random entries, quick exits (control) | -48.4% | -70.9% | -72.5% / 0 of 3 | none (-21.8) | 4532 | 0.42 | -69.6% (978) | -68.4% (1042) | -79.5% (1215) | -66.1% (1297)* | fails |

Periods: 1 = 2024-12-09 to 2025-06-10, 2 = 2025-06-10 to 2025-12-09, 3 = 2025-12-09 to 2026-06-10, 4 = 2026-06-10 to 2026-12-09 (overlaps the 90-day test)

## Why it doesn't work

Before a strategy is given up on: does it pick the wrong side, have no edge before costs, or pick the right side but give it back (exits)? And in which market does it win or lose (mood at entry, all 4 periods)?

- **S120823**: picks the right side before costs (+2.14% its way after 24 h vs +0.00% random) but doesn't keep enough of it: exits or costs; entries: the price went one risk unit its way before one against 60% of the time (random entries 47%); by market: down markets $+5121 (42 trades, PF 2.70), up markets $-3249 (53 trades, PF 0.56); exit: 'target 3R, stop x2' would have averaged +2.41% a trade vs -0.33% with its own exits (periods 1-2).
- **N120816**: no real edge before costs (+0.29% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 52% of the time (random entries 47%); by market: down markets $+1146 (211 trades, PF 1.08), up markets $+1062 (171 trades, PF 1.10), choppy markets $-2092 (144 trades, PF 0.79); exit: 'target 1.5R, stop x1.5' would have averaged -0.43% a trade vs -0.61% with its own exits (periods 1-2).
- **UC4**: picks the right side before costs (+0.85% its way after 24 h vs +0.00% random) but doesn't keep enough of it: exits or costs; entries: the price went one risk unit its way before one against 65% of the time (random entries 47%); by market: down markets $+309 (108 trades, PF 1.25), up markets $-175 (72 trades, PF 0.82), choppy markets $-385 (67 trades, PF 0.67); exit: 'target 3R, stop x2' would have averaged +1.24% a trade vs +0.05% with its own exits (periods 1-2).
- **UC1**: picks the wrong side: before costs its trades moved -0.40% its way after 24 h, random entries +0.00%; entries: the price went one risk unit its way before one against 40% of the time (random entries 47%): entry timing looks no better than random; by market: choppy markets $+134 (23 trades, PF 1.55), down markets $-173 (40 trades, PF 0.74), up markets $-551 (40 trades, PF 0.33); exit: 'target 1R' would have averaged -0.11% a trade vs -0.53% with its own exits (periods 1-2).
- **UC2**: picks the right side before costs (+0.50% its way after 24 h vs +0.00% random) but doesn't keep enough of it: exits or costs; entries: the price went one risk unit its way before one against 46% of the time (random entries 47%): entry timing looks no better than random; by market: down markets $-45 (32 trades, PF 0.92), choppy markets $-216 (34 trades, PF 0.60), up markets $-338 (27 trades, PF 0.26); exit: 'hold 1h, stop x1.5' would have averaged -0.19% a trade vs -0.41% with its own exits (periods 1-2).
- **UC5**: no real edge before costs (+0.14% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 45% of the time (random entries 47%): entry timing looks no better than random; by market: choppy markets $+113 (33 trades, PF 1.27), down markets $-348 (38 trades, PF 0.51); exit: 'target 3R, stop x2' would have averaged -0.08% a trade vs -1.21% with its own exits (periods 1-2).
- **UC6**: picks the right side before costs (+0.46% its way after 24 h vs +0.00% random) but doesn't keep enough of it: exits or costs; entries: the price went one risk unit its way before one against 53% of the time (random entries 47%); by market: down markets $-506 (36 trades, PF 0.28); exit: 'hold 12h' would have averaged +0.37% a trade vs -0.22% with its own exits (periods 1-2).
- **R120803**: picks the right side before costs (+0.88% its way after 24 h vs +0.00% random) but doesn't keep enough of it: exits or costs; entries: the price went one risk unit its way before one against 54% of the time (random entries 47%); by market: up markets $+141 (82 trades, PF 1.02), choppy markets $-1277 (88 trades, PF 0.82); exit: 'hold 24h, stop x2' would have averaged +0.81% a trade vs -1.56% with its own exits (periods 1-2).
- **G3**: picks the wrong side: before costs its trades moved -0.39% its way after 24 h, random entries +0.00%; entries: the price went one risk unit its way before one against 51% of the time (random entries 47%); by market: down markets $-2180 (310 trades, PF 0.91).
- **S120708**: picks the right side before costs (+0.34% its way after 24 h vs +0.00% random) but doesn't keep enough of it: exits or costs; entries: the price went one risk unit its way before one against 50% of the time (random entries 47%); by market: up markets $+328 (114 trades, PF 1.06), choppy markets $-491 (116 trades, PF 0.91), down markets $-2849 (154 trades, PF 0.64); exit: 'hold 12h, stop x2' would have averaged +0.15% a trade vs -1.25% with its own exits (periods 1-2).
- **UC3**: no real edge before costs (-0.01% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 39% of the time (random entries 47%): entry timing looks no better than random; by market: choppy markets $-460 (68 trades, PF 0.59), up markets $-732 (96 trades, PF 0.56), down markets $-2201 (131 trades, PF 0.35); exit: 'target 3R' would have averaged +0.14% a trade vs -0.83% with its own exits (periods 1-2).
- **L1**: no real edge before costs (+0.15% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 49% of the time (random entries 47%); exit: 'target 2R, 12h, stop x1.5' would have averaged +0.15% a trade vs -1.28% with its own exits (periods 1-2).
- **MD1**: no real edge before costs (+0.22% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 49% of the time (random entries 47%): entry timing looks no better than random; by market: up markets $-4291 (462 trades, PF 0.83); exit: 'hold 24h, stop x2' would have averaged -0.36% a trade vs -0.67% with its own exits (periods 1-2).
- **TD2**: no real edge before costs (-0.26% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 46% of the time (random entries 47%): entry timing looks no better than random; by market: choppy markets $-1783 (78 trades, PF 0.75), down markets $-3654 (169 trades, PF 0.76); exit: 'hold 1h, stop x1.5' would have averaged -0.54% a trade vs -3.13% with its own exits (periods 1-2).
- **M**: no real edge before costs (-0.09% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 49% of the time (random entries 47%): entry timing looks no better than random; by market: choppy markets $+762 (151 trades, PF 1.08), up markets $-323 (214 trades, PF 0.97), down markets $-5920 (138 trades, PF 0.38); exit: 'hold 1h, stop x1.5' would have averaged -0.30% a trade vs -1.31% with its own exits (periods 1-2).
- **X120901**: no real edge before costs (-0.01% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 52% of the time (random entries 47%); by market: down markets $-1415 (266 trades, PF 0.90), up markets $-2068 (208 trades, PF 0.82), choppy markets $-2988 (189 trades, PF 0.74); exit: 'target 1R, stop x2' would have averaged -0.39% a trade vs -0.51% with its own exits (periods 1-2).
- **S120720**: no real edge before costs (-0.03% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 50% of the time (random entries 47%); by market: choppy markets $-110 (122 trades, PF 0.98), up markets $-4569 (196 trades, PF 0.68), down markets $-5742 (208 trades, PF 0.62); exit: 'hold 4h, stop x1.5' would have averaged +0.11% a trade vs -1.47% with its own exits (periods 1-2).
- **A**: no real edge before costs (-0.11% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 48% of the time (random entries 47%): entry timing looks no better than random; by market: choppy markets $-217 (432 trades, PF 0.73), up markets $-307 (358 trades, PF 0.66), down markets $-350 (548 trades, PF 0.60); exit: 'hold 24h' would have averaged -0.64% a trade vs -0.85% with its own exits (periods 1-2).
- **Y**: no real edge before costs (+0.00% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 47% of the time (random entries 47%): entry timing looks no better than random; by market: down markets $-4947 (872 trades, PF 0.72), choppy markets $-5000 (717 trades, PF 0.69), up markets $-7508 (709 trades, PF 0.62); exit: 'target 3R, stop x1.5' would have averaged -0.48% a trade vs -1.09% with its own exits (periods 1-2).
- **Z**: no real edge before costs (+0.03% its way after 24 h vs +0.00% random), so fees and slippage decide: mostly a cost problem; entries: the price went one risk unit its way before one against 49% of the time (random entries 47%): entry timing looks no better than random; by market: choppy markets $-9181 (1574 trades, PF 0.42), up markets $-9377 (1366 trades, PF 0.42), down markets $-9809 (1592 trades, PF 0.43); exit: 'target 3R, stop x1.5' would have averaged -0.27% a trade vs -1.26% with its own exits (periods 1-2).

## Rescue attempts

One fix per strategy, chosen on periods 1-2 only (market filter, exit or flip). Rescued only if the fixed version passes the full rule above AND makes money on average in periods 3-4, which the fix wasn't chosen on. Rescued versions join the lab.

| Strategy | Fix | Average per 6 months | Trades | Profit factor | Period 1 | Period 2 | Period 3 | Period 4 | Rescued |
|---|---|---|---|---|---|---|---|---|
| S120823 | only in down markets | +13.3% | 42 | 2.54 | +9.0% (12) | +11.0% (13) | +42.6% (9) | -9.6% (8) | no |
| S120823 | exit: target 3R, stop x2 | +11.7% | 95 | 1.35 | +6.8% (33) | +33.6% (26) | +17.2% (15) | -10.6% (21) | **yes** |
| N120816 | only in up markets | +2.9% | 175 | 1.08 | -4.2% (71) | -0.3% (31) | +19.8% (33) | -4.0% (40) | no |
| N120816 | flipped | -12.4% | 524 | 0.86 | -15.8% (152) | -7.8% (124) | -8.2% (118) | -17.9% (130) | no |
| UC4 | only in up markets | -0.5% | 72 | 0.8 | +0.0% (29) | +1.6% (15) | -1.8% (10) | -1.9% (18) | no |
| UC4 | exit: target 3R, stop x2 | +9.6% | 227 | 1.68 | +8.9% (68) | +11.7% (47) | +3.1% (50) | +14.7% (62) | **yes** |
| UC1 | only in down markets | -0.4% | 40 | 0.75 | +2.7% (12) | +0.2% (10) | -4.8% (14) | +0.3% (4) | no |
| UC1 | entry: wait for a 0.5% cheaper price (up to 1 h) | -1.4% | 56 | 0.59 | +0.2% (23) | -6.1% (19) | -0.4% (11) | +0.8% (3) | no |
| UC2 | only in chop markets | -0.5% | 34 | 0.61 | +0.6% (9) | +0.6% (14) | -3.2% (11) | +0.0% (0) | no |
| UC5 | only in chop markets | +0.3% | 33 | 1.3 | +2.9% (16) | -2.2% (4) | -0.5% (6) | +1.1% (7) | no |
| UC5 | entry: wait for a 0.5% cheaper price (up to 1 h) | -0.4% | 39 | 0.74 | -2.9% (18) | -1.1% (6) | +2.2% (15) | +0.0% (0) | no |
| UC6 | exit: hold 12h | -0.8% | 57 | 0.74 | -0.1% (18) | +0.9% (14) | -2.3% (17) | -1.9% (8) | no |
| R120803 | exit: hold 24h, stop x2 | +2.8% | 214 | 1.09 | -3.4% (61) | +8.4% (53) | +2.2% (41) | +4.2% (59) | no |
| G3 | flipped | -4.6% | 294 | 0.91 | -12.9% (65) | -29.4% (90) | +18.0% (74) | +6.0% (65) | no |
| S120708 | only in chop markets | -0.6% | 117 | 0.96 | -3.6% (30) | +9.6% (36) | -5.4% (26) | -3.2% (25) | no |
| S120708 | exit: hold 12h, stop x2 | -2.5% | 399 | 0.95 | -8.9% (103) | +2.7% (102) | -16.9% (91) | +13.0% (103) | no |

## Is it the entry, or just the exit and the market?

Every strategy that holds up or was rescued, re-run next to twins with the same coins, side and exit: random entries at about the same rate and, for a time-of-day rule, the same rule at other hours. A real entry edge beats random entries by 0.2%+ a trade in most periods. Beta: how much its daily results follow Bitcoin (-1 = a plain Bitcoin short).

| Strategy | Per trade | Random entries, same exit | Per period: it / random | Other hours | Beta to BTC | Verdict |
|---|---|---|---|---|---|---|
| S120734. Momentum +2.7% in 2 candles · 5m | +0.46% | -0.25% | -1.16% / -1.13%, +1.13% / -2.15%, +1.08% / +0.55%, +1.07% / +1.71% | — | 0.17 | random entries with the same exit do about as well (-0.25% vs +0.46% a trade): the profit comes from the exit or the market's direction, not the entry |
| S120823~exit. Bounce after a 7% drop · 5m · exit: target 3R, stop x2 | +1.36% | -0.43% | +0.48% / +1.55%, +3.45% / +2.27%, +3.64% / -2.11%, -1.49% / -4.46% | — | 0.24 | the entry adds +1.79% a trade over random entries with the same exit (better in 3 of 4 periods) |
| UC4~exit. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise · e | +0.85% | -0.11% | +0.61% / -0.04%, +1.43% / -0.51%, +0.25% / +0.32%, +1.13% / -0.19% | 3:00 ET: -0.50%, 7:00 ET: -0.36%, 14:00 ET: +0.26%, 16:00 ET: -0.56%, 20:00 ET: -0.63% | -0.13 | the entry adds +0.96% a trade over random entries with the same exit (better in 3 of 4 periods); 1 of 5 other hours also make money |

Can't be checked here (not failed): C (looks every minute (live lab only)); O (looks every minute (live lab only)); R (looks every minute (live lab only)); V (looks every minute (live lab only)); SM1 (looks every minute (live lab only)); SM2 (looks every minute (live lab only)); SM3 (looks every minute (live lab only)); SM4 (looks every minute (live lab only)); SF (looks every minute (live lab only)); SG (looks every minute (live lab only)).

Costly coins (Coinbase futures cost per side above 0.3% at today's prices; still tested, but short-term trades on them rarely pay): SHIB 0.57%, DOT 0.41%, AVAX 0.38%.

Each period: return on $500 and (closed trades). Today's coin list is used for the whole 2 years, so coins that died earlier are missing, which flatters buying strategies.

Coins: AAVE, ADA, ARB, AVAX, BAT, BCH, BNB, BONK, BTC, CRV, DOGE, DOT, ENA, ETH, FIL, GRT, HBAR, HYPE, LDO, LINK, LTC, NEAR, ONDO, PAXG, PEPE, POL, RENDER, SHIB, SKY, SOL, SUI, SUSHI, TRUMP, UNI, WIF, XLM, XRP, XTZ, YFI, ZEC. Contract list: saved file, 29 contracts, updated 2026-12-09T15:56:26Z. Code: 4fe2b56ca2cd.
