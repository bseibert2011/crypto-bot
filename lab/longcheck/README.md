# The 2-year check

730 days of 15-minute Coinbase prices (2024-12-09 to 2026-12-09), 40 coins, same engine, fees and slippage as the daily 90-day test, split into four 6-month periods. Each period starts fresh with $500 (otherwise the house rules end a strategy for good after one bad stretch). A strategy holds up only if it made money in 3 of the 4 periods, with a profit factor of 1.1+ over all of them and 50+ trades. Nothing goes to the contest bot without passing this.

Unseen = only the periods that don't overlap the 90-day test the strategies were picked on (marked *): the fairest view of how they do on prices they were never chosen for. Shown for information; the holds-up rule is unchanged.

| Strategy | 90-day test | Average per 6 months | Unseen periods: average / made money | Trades | Profit factor | Period 1 | Period 2 | Period 3 | Period 4 | Holds up |
|---|---|---|---|---|---|---|---|---|---|---|
| S120734. Momentum +2.7% in 2 candles · 5m | +12.8% | +8.5% | +5.1% / 2 of 3 | 364 | 1.15 | -23.2% (102) | +20.1% (99) | +18.6% (79) | +18.8% (84)* | **yes** |
| S120823. Bounce after a 7% drop · 5m | +7.3% | +5.6% | +13.0% / 2 of 3 | 112 | 1.18 | -22.5% (41) | +14.6% (31) | +47.0% (15) | -16.6% (25)* | no |
| N120816. Short: early signs of a drop: S&P 500 over the last hour (ma | +19.2% | +2.9% | -2.7% / 1 of 3 | 519 | 1.03 | -24.4% (169) | -17.2% (127) | +33.4% (113) | +19.7% (110)* | no |
| R120801. Volume spike (5x), futures fees · up/chop market only | +17.1% | +0.9% | -3.9% / 1 of 3 | 236 | 1.03 | -23.7% (73) | +13.4% (59) | -1.3% (43) | +15.3% (61)* | no |
| UC4. Short: Placebo 11 AM ET: BTC/ETH/SOL/XRP after a 1% rise | — | -1.1% | -1.5% / 1 of 3 | 249 | 0.89 | +4.7% (70) | -4.8% (49) | -4.3% (67) | -0.0% (63)* | no |
| UC6. Short: Placebo 2 AM ET: BTC/ETH/SOL/XRP after a 1% rise | — | -1.6% | -1.5% / 1 of 3 | 57 | 0.39 | -2.0% (18) | +0.2% (14) | -2.8% (17) | -1.7% (8)* | no |
| UC1. US-close fade 4 PM ET: buy BTC/ETH/SOL/XRP after a 1% fall | — | -1.8% | -2.8% / 1 of 3 | 103 | 0.65 | +2.2% (44) | -5.0% (32) | -5.5% (16) | +1.3% (11)* | no |
| UC2. Short: US-close fade 4 PM ET: BTC/ETH/SOL/XRP after a 1% ris | — | -1.9% | -1.9% / 0 of 3 | 93 | 0.58 | -1.4% (41) | -0.9% (19) | -3.2% (28) | -1.9% (5)* | no |
| UC5. Placebo 2 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | — | -1.9% | -2.9% / 0 of 3 | 87 | 0.58 | -3.4% (37) | -3.1% (7) | -2.0% (34) | +0.9% (9)* | no |
| G3. Grok exit on our best short: down market, 2.5x target | +7.8% | -2.7% | +0.5% / 1 of 3 | 300 | 0.96 | -11.4% (73) | -16.9% (73) | +29.8% (80) | -12.4% (74)* | no |
| S120708. Volume spike +2.0% on 5.0x volume · 5m | +15.0% | -7.1% | -13.9% / 1 of 3 | 393 | 0.87 | -20.0% (104) | +1.2% (103) | -23.0% (90) | +13.4% (96)* | no |
| L1. Volume spike +2.0% on 5.0x volume · 5m · limit buys | +14.7% | -7.9% | -13.4% / 0 of 3 | 381 | 0.86 | -11.6% (101) | -5.4% (102) | -23.2% (87) | +8.8% (91)* | no |
| UC3. Placebo 11 AM ET: buy BTC/ETH/SOL/XRP after a 1% fall | — | -9.8% | -10.7% / 0 of 3 | 299 | 0.46 | -9.3% (78) | -8.6% (101) | -14.1% (55) | -7.2% (65)* | no |
| MD1. Contest rules, up market only | +29.8% | -12.1% | -22.8% / 0 of 3 | 473 | 0.82 | -39.2% (167) | -0.6% (89) | -28.6% (93) | +20.1% (124)* | no |
| M. Big breakouts | +15.6% | -12.1% | -20.4% / 1 of 3 | 505 | 0.86 | -50.5% (151) | +17.5% (126) | -28.3% (107) | +13.0% (121)* | no |
| X120901. Short: early signs of a drop: S&P 500 over the last hour (ma | +25.8% | -14.7% | -23.1% / 0 of 3 | 657 | 0.85 | -42.2% (182) | -24.5% (162) | -2.5% (158) | +10.4% (155)* | no |
| N120805. Short: daily downtrend, new 20-day low · sweep: time limit x | +23.0% | -14.7% | -20.3% / 1 of 3 | 252 | 0.73 | -34.9% (53) | -30.9% (61) | +4.8% (77) | +2.1% (61)* | no |
| A. Current bot | -6.2% | -27.2% | -28.1% / 0 of 3 | 474 | 0.63 | -24.7% (107) | -23.8% (121) | -35.8% (102) | -24.7% (144)* | no |
| S120720. Volume spike +2.4% on 3.2x volume · 5m | +13.9% | -30.4% | -34.0% / 0 of 3 | 534 | 0.69 | -43.7% (147) | -29.7% (144) | -28.6% (110) | -19.7% (133)* | no |
| Y. Random entries (control) | -40.2% | -35.5% | -39.3% / 0 of 3 | 1654 | 0.72 | -36.5% (321) | -28.9% (457) | -52.6% (358) | -24.1% (518)* | no |
| Z. Random entries, quick exits (control) | -47.9% | -53.8% | -53.8% / 0 of 3 | 2622 | 0.5 | -49.0% (541) | -50.0% (735) | -62.5% (588) | -53.5% (758)* | no |

Periods: 1 = 2024-12-09 to 2025-06-10, 2 = 2025-06-10 to 2025-12-09, 3 = 2025-12-09 to 2026-06-10, 4 = 2026-06-10 to 2026-12-09 (overlaps the 90-day test)

Can't be checked here (not failed): C (looks every minute (live lab only)); O (looks every minute (live lab only)); R (looks every minute (live lab only)); V (looks every minute (live lab only)); SM1 (looks every minute (live lab only)); SM2 (looks every minute (live lab only)); SM3 (looks every minute (live lab only)); SM4 (looks every minute (live lab only)); SF (looks every minute (live lab only)); SG (looks every minute (live lab only)).

Costly coins (Coinbase futures cost per side above 0.3% at today's prices; still tested, but short-term trades on them rarely pay): SHIB 0.58%, DOT 0.42%, AVAX 0.39%.

Each period: return on $500 and (closed trades). Today's coin list is used for the whole 2 years, so coins that died earlier are missing, which flatters buying strategies.

Coins: AAVE, ADA, ARB, AVAX, BAT, BCH, BNB, BONK, BTC, CRV, DOGE, DOT, ENA, ETH, FIL, GRT, HBAR, HYPE, LDO, LINK, LTC, NEAR, ONDO, PAXG, PEPE, POL, RENDER, SHIB, SKY, SOL, SUI, SUSHI, TRUMP, UNI, WIF, XLM, XRP, XTZ, YFI, ZEC. Contract list: saved file, 29 contracts, updated unknown. Code: 8bf424529c9e.
