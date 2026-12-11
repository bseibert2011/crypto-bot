# Support and resistance by Brandon's rules, tested

Run 2026-12-11T16:54:14Z, 2 years (2024-12-11 to 2026-12-11) in four 6-month periods, each starting fresh, trading on the 1-hour chart; lines by docs/sr-rules.md (bot/lab/sr.py). 60 ways, all set before testing: a real edge wins in most of the ways its pattern can be drawn, not in one.

## By pattern

| Pattern | Side | Ways that made money | Steady (3+ of 4 periods) | Median per 6 months | Best way | Best |
|---|---|---|---|---|---|---|
| Resistance zone break | long | 2 of 6 | 1 | -9.0% | Resistance zone break, lines on daily chart, 2+ touches | +7.1% |
| Role-reversal retest | short | 1 of 6 | 1 | -10.0% | Short: Role-reversal retest, lines on daily chart, 3+ touches | +3.5% |
| Downtrend-line break | long | 0 of 6 | 0 | -6.8% | Downtrend-line break, lines on 4-hour chart, 2+ touches | -3.6% |
| Support zone bounce | short | 0 of 6 | 0 | -8.7% | Short: Support zone bounce, lines on daily chart, 3+ touches | -4.3% |
| Downtrend-line break | short | 0 of 6 | 0 | -12.0% | Short: Downtrend-line break, lines on 4-hour chart, 3+ touches | -10.4% |
| Resistance zone break | short | 0 of 6 | 0 | -12.2% | Short: Resistance zone break, lines on daily chart, 2+ touches | -1.9% |
| Uptrend-line bounce | short | 0 of 6 | 0 | -18.4% | Short: Uptrend-line bounce, lines on daily chart, 2+ touches | -7.3% |
| Role-reversal retest | long | 0 of 6 | 0 | -19.2% | Role-reversal retest, lines on daily chart, 3+ touches | -7.7% |
| Support zone bounce | long | 0 of 6 | 0 | -24.7% | Support zone bounce, lines on daily chart, 3+ touches | -10.3% |
| Uptrend-line bounce | long | 0 of 6 | 0 | -34.2% | Uptrend-line bounce, lines on daily chart, 2+ touches | -26.2% |

## Yardsticks: random entries with the same exits

| Yardstick | Per 6 months | Per trade | Trades |
|---|---|---|---|
| Random entries, bounce exit, long | -26.7% | -0.60% | 843 |
| Random entries, bounce exit, short | -14.6% | -0.30% | 825 |
| Random entries, runner exit, long | -16.4% | -0.29% | 868 |
| Random entries, runner exit, short | -22.5% | -0.39% | 901 |

## Every way

| Way | Per 6 months | Periods | Made money | Per trade | Trades | Coins | Bull / Bear / Sideways per trade |
|---|---|---|---|---|---|---|---|
| Resistance zone break, lines on daily chart, 2+ touches | +7.1% | -6.2%, -0.8%, +18.3%, +17.2% | 2 of 4 | +0.51% | 178 | 13 of 21 | +0.30% (81) / +1.95% (24) / +0.25% (73) |
| Short: Role-reversal retest, lines on daily chart, 3+ touches | +3.5% | +11.6%, -11.8%, +0.1%, +14.0% | 3 of 4 | +0.12% | 236 | 11 of 20 | -0.53% (38) / +0.07% (103) / +0.43% (95) |
| Resistance zone break, lines on daily chart, 3+ touches | +2.7% | -1.5%, +6.4%, +3.3%, +2.5% | 3 of 4 | +0.56% | 65 | 5 of 11 | +0.95% (27) / +2.19% (7) / -0.15% (31) |
| Short: Resistance zone break, lines on daily chart, 2+ touches | -1.9% | -2.9%, -1.9%, +8.6%, -11.4% | 1 of 4 | -0.04% | 251 | 11 of 22 | +0.99% (43) / -0.29% (101) / -0.22% (107) |
| Short: Resistance zone break, lines on daily chart, 3+ touches | -1.9% | -3.3%, -12.4%, +12.3%, -4.1% | 1 of 4 | -0.16% | 126 | 8 of 18 | -0.72% (25) / +0.05% (55) / -0.10% (46) |
| Short: Role-reversal retest, lines on daily chart, 2+ touches | -2.0% | -3.9%, -2.9%, -3.0%, +1.7% | 1 of 4 | +0.03% | 480 | 8 of 22 | -0.22% (84) / -0.05% (208) / +0.23% (188) |
| Downtrend-line break, lines on 4-hour chart, 2+ touches | -3.6% | -36.8%, +21.2%, -17.6%, +18.8% | 2 of 4 | -0.11% | 858 | 9 of 24 | +0.17% (254) / +0.01% (268) / -0.42% (336) |
| Short: Support zone bounce, lines on daily chart, 3+ touches | -4.3% | -2.5%, -5.5%, -2.9%, -6.4% | 0 of 4 | -0.36% | 120 | 7 of 18 | -0.65% (36) / +0.93% (30) / -0.88% (54) |
| Downtrend-line break, lines on daily chart, 3+ touches | -4.5% | -7.6%, -5.1%, +5.7%, -10.9% | 1 of 4 | -0.07% | 413 | 8 of 24 | -0.28% (108) / +0.14% (125) / -0.09% (180) |
| Short: Support zone bounce, lines on daily chart, 2+ touches | -5.0% | +7.9%, -7.5%, +4.1%, -24.6% | 2 of 4 | -0.11% | 424 | 10 of 23 | -0.97% (153) / -0.02% (113) / +0.65% (158) |
| Downtrend-line break, lines on daily chart, 2+ touches | -6.8% | -8.0%, -10.5%, +4.6%, -13.2% | 1 of 4 | -0.16% | 422 | 6 of 24 | -0.42% (113) / +0.12% (126) / -0.19% (183) |
| Downtrend-line break, lines on 4-hour chart, 3+ touches | -7.0% | -36.2%, +20.4%, -16.6%, +4.6% | 2 of 4 | -0.16% | 849 | 9 of 24 | -0.01% (251) / -0.00% (267) / -0.39% (331) |
| Short: Uptrend-line bounce, lines on daily chart, 2+ touches | -7.3% | -21.1%, +11.0%, -10.3%, -8.9% | 1 of 4 | -0.09% | 841 | 9 of 23 | -0.28% (285) / +0.10% (231) / -0.07% (325) |
| Short: Uptrend-line bounce, lines on daily chart, 3+ touches | -7.3% | -21.1%, +11.0%, -10.3%, -8.9% | 1 of 4 | -0.09% | 841 | 9 of 23 | -0.28% (285) / +0.10% (231) / -0.07% (325) |
| Role-reversal retest, lines on daily chart, 3+ touches | -7.7% | -8.9%, -10.1%, -18.3%, +6.3% | 1 of 4 | -0.78% | 129 | 4 of 14 | -0.49% (66) / -0.80% (23) / -1.25% (40) |
| Short: Support zone bounce, lines on 1-hour chart, 3+ touches | -8.7% | +8.0%, -15.3%, -8.5%, -18.9% | 1 of 4 | -0.07% | 946 | 7 of 24 | -0.04% (287) / -0.03% (303) / -0.13% (356) |
| Resistance zone break, lines on 4-hour chart, 3+ touches | -9.0% | -27.8%, -7.9%, +6.5%, -6.8% | 1 of 4 | -0.37% | 440 | 10 of 24 | -0.74% (140) / +0.67% (108) / -0.67% (192) |
| Short: Support zone bounce, lines on 4-hour chart, 2+ touches | -9.3% | +1.6%, +14.4%, -21.9%, -31.2% | 2 of 4 | -0.10% | 1024 | 8 of 24 | -0.01% (322) / -0.14% (294) / -0.15% (408) |
| Short: Role-reversal retest, lines on 4-hour chart, 3+ touches | -10.0% | -12.1%, -11.1%, -9.7%, -7.2% | 0 of 4 | -0.18% | 626 | 9 of 24 | -0.21% (164) / -0.40% (213) / +0.02% (249) |
| Support zone bounce, lines on daily chart, 3+ touches | -10.3% | -6.3%, -4.0%, -21.7%, -9.2% | 0 of 4 | -0.68% | 186 | 5 of 19 | -1.04% (35) / -0.25% (82) / -1.00% (69) |
| Short: Downtrend-line break, lines on 4-hour chart, 3+ touches | -10.4% | +0.3%, -32.6%, +1.0%, -10.3% | 2 of 4 | -0.20% | 810 | 10 of 24 | -0.59% (254) / -0.09% (238) / +0.03% (318) |
| Short: Downtrend-line break, lines on 4-hour chart, 2+ touches | -11.6% | -3.8%, -33.0%, +2.6%, -12.1% | 1 of 4 | -0.24% | 824 | 8 of 24 | -0.70% (259) / -0.17% (246) / +0.09% (319) |
| Short: Downtrend-line break, lines on daily chart, 3+ touches | -12.0% | -32.9%, -12.4%, +4.9%, -7.8% | 1 of 4 | -0.39% | 468 | 6 of 23 | -0.59% (139) / -0.46% (124) / -0.22% (205) |
| Short: Resistance zone break, lines on 4-hour chart, 3+ touches | -12.2% | -6.2%, -10.6%, -24.4%, -7.5% | 0 of 4 | -0.29% | 454 | 6 of 24 | -0.28% (114) / -0.14% (146) / -0.41% (194) |
| Short: Role-reversal retest, lines on 1-hour chart, 3+ touches | -12.7% | -0.6%, -24.0%, -5.4%, -20.6% | 0 of 4 | -0.16% | 842 | 9 of 24 | -0.21% (263) / +0.02% (250) / -0.25% (329) |
| Short: Support zone bounce, lines on 4-hour chart, 3+ touches | -12.9% | -21.0%, -7.1%, -11.5%, -12.2% | 0 of 4 | -0.24% | 678 | 7 of 24 | -0.21% (205) / -0.15% (196) / -0.32% (277) |
| Short: Downtrend-line break, lines on daily chart, 2+ touches | -13.6% | -33.2%, -20.5%, +4.8%, -5.5% | 1 of 4 | -0.43% | 477 | 6 of 23 | -0.64% (142) / -0.54% (126) / -0.21% (209) |
| Resistance zone break, lines on 1-hour chart, 3+ touches | -13.9% | -47.5%, -3.9%, -5.3%, +1.2% | 1 of 4 | -0.37% | 784 | 9 of 24 | -0.24% (243) / -0.29% (232) / -0.54% (309) |
| Resistance zone break, lines on 4-hour chart, 2+ touches | -14.2% | -32.7%, +7.5%, -16.1%, -15.5% | 1 of 4 | -0.41% | 581 | 9 of 24 | -0.41% (184) / -0.36% (164) / -0.44% (233) |
| Short: Role-reversal retest, lines on 4-hour chart, 2+ touches | -14.8% | -26.6%, -19.8%, -6.1%, -6.5% | 0 of 4 | -0.23% | 822 | 8 of 24 | -0.34% (226) / -0.35% (288) / -0.03% (308) |
| Short: Resistance zone break, lines on 1-hour chart, 2+ touches | -15.4% | -27.9%, -26.7%, +14.5%, -21.6% | 1 of 4 | -0.25% | 795 | 8 of 24 | -0.40% (237) / -0.41% (244) / -0.02% (314) |
| Short: Role-reversal retest, lines on 1-hour chart, 2+ touches | -16.6% | -9.4%, -30.3%, -9.9%, -16.7% | 0 of 4 | -0.26% | 974 | 8 of 24 | -0.28% (291) / -0.44% (301) / -0.11% (382) |
| Role-reversal retest, lines on daily chart, 2+ touches | -17.1% | -21.8%, -19.6%, -24.1%, -3.1% | 0 of 4 | -0.71% | 360 | 5 of 20 | -0.57% (209) / -1.18% (46) / -0.77% (105) |
| Short: Downtrend-line break, lines on 1-hour chart, 2+ touches | -17.2% | -36.6%, -33.2%, +8.2%, -7.0% | 1 of 4 | -0.33% | 1045 | 4 of 24 | -0.62% (322) / -0.25% (318) / -0.17% (405) |
| Short: Support zone bounce, lines on 1-hour chart, 2+ touches | -17.5% | -19.1%, -12.8%, -9.2%, -28.8% | 0 of 4 | -0.24% | 1148 | 8 of 24 | -0.40% (348) / -0.28% (361) / -0.09% (439) |
| Short: Resistance zone break, lines on 4-hour chart, 2+ touches | -17.8% | -25.7%, -24.5%, -2.6%, -18.3% | 0 of 4 | -0.39% | 568 | 5 of 24 | -0.60% (147) / -0.46% (190) / -0.20% (231) |
| Short: Uptrend-line bounce, lines on 4-hour chart, 2+ touches | -18.4% | -12.9%, -19.1%, -5.3%, -36.5% | 0 of 4 | -0.23% | 1083 | 10 of 23 | -0.61% (337) / -0.08% (328) / -0.06% (418) |
| Short: Uptrend-line bounce, lines on 4-hour chart, 3+ touches | -18.4% | -12.9%, -19.1%, -5.3%, -36.5% | 0 of 4 | -0.23% | 1083 | 10 of 23 | -0.61% (337) / -0.08% (328) / -0.06% (418) |
| Role-reversal retest, lines on 1-hour chart, 3+ touches | -19.2% | -27.8%, -19.6%, -16.0%, -13.6% | 0 of 4 | -0.50% | 822 | 5 of 24 | -0.68% (259) / -0.01% (239) / -0.72% (324) |
| Downtrend-line break, lines on 1-hour chart, 2+ touches | -20.6% | -11.4%, -1.6%, -53.2%, -16.3% | 0 of 4 | -0.37% | 1128 | 6 of 24 | -0.14% (340) / -0.65% (359) / -0.32% (429) |
| Short: Uptrend-line bounce, lines on 1-hour chart, 2+ touches | -20.7% | -18.7%, -41.0%, -11.5%, -11.6% | 0 of 4 | -0.33% | 1151 | 7 of 24 | -0.61% (334) / -0.20% (368) / -0.23% (449) |
| Short: Uptrend-line bounce, lines on 1-hour chart, 3+ touches | -20.7% | -18.7%, -41.0%, -11.5%, -11.6% | 0 of 4 | -0.33% | 1151 | 7 of 24 | -0.61% (334) / -0.20% (368) / -0.23% (449) |
| Role-reversal retest, lines on 1-hour chart, 2+ touches | -21.0% | -26.5%, -23.1%, -29.7%, -4.8% | 0 of 4 | -0.50% | 938 | 8 of 24 | -0.35% (298) / -0.35% (287) / -0.75% (353) |
| Short: Resistance zone break, lines on 1-hour chart, 3+ touches | -21.1% | -29.1%, -27.5%, -4.3%, -23.3% | 0 of 4 | -0.37% | 709 | 7 of 24 | -0.51% (208) / -0.33% (210) / -0.31% (291) |
| Resistance zone break, lines on 1-hour chart, 2+ touches | -21.6% | -48.4%, +0.8%, -37.1%, -1.7% | 1 of 4 | -0.49% | 911 | 6 of 24 | -0.01% (262) / -0.30% (274) / -0.97% (375) |
| Short: Downtrend-line break, lines on 1-hour chart, 3+ touches | -22.0% | -46.7%, -30.2%, -2.3%, -8.7% | 0 of 4 | -0.39% | 1037 | 5 of 24 | -0.72% (317) / -0.35% (315) / -0.15% (405) |
| Role-reversal retest, lines on 4-hour chart, 2+ touches | -22.3% | -29.4%, +8.7%, -38.4%, -30.0% | 1 of 4 | -0.61% | 719 | 5 of 24 | -0.61% (241) / -0.80% (181) / -0.50% (297) |
| Downtrend-line break, lines on 1-hour chart, 3+ touches | -23.6% | -7.9%, -19.2%, -48.3%, -18.9% | 0 of 4 | -0.40% | 1124 | 5 of 24 | -0.30% (338) / -0.55% (360) / -0.36% (426) |
| Support zone bounce, lines on 4-hour chart, 3+ touches | -24.5% | -30.6%, -21.3%, -27.0%, -19.0% | 0 of 4 | -0.60% | 687 | 6 of 24 | -0.32% (209) / -1.09% (207) / -0.43% (271) |
| Support zone bounce, lines on daily chart, 2+ touches | -24.7% | -13.6%, -35.3%, -41.0%, -8.7% | 0 of 4 | -0.79% | 481 | 5 of 23 | -0.67% (128) / -0.68% (181) / -0.99% (172) |
| Support zone bounce, lines on 1-hour chart, 2+ touches | -24.8% | -49.7%, -4.7%, -30.0%, -14.9% | 0 of 4 | -0.53% | 1155 | 6 of 24 | -0.59% (363) / -0.44% (343) / -0.54% (449) |
| Uptrend-line bounce, lines on daily chart, 2+ touches | -26.2% | -33.4%, -25.4%, -23.8%, -22.4% | 0 of 4 | -0.61% | 834 | 4 of 23 | -0.65% (220) / -0.49% (251) / -0.68% (363) |
| Uptrend-line bounce, lines on daily chart, 3+ touches | -26.2% | -33.4%, -25.4%, -23.8%, -22.4% | 0 of 4 | -0.61% | 834 | 4 of 23 | -0.65% (220) / -0.49% (251) / -0.68% (363) |
| Role-reversal retest, lines on 4-hour chart, 3+ touches | -27.1% | -29.9%, -23.5%, -30.6%, -24.6% | 0 of 4 | -0.83% | 583 | 4 of 24 | -0.82% (196) / -1.45% (133) / -0.51% (254) |
| Support zone bounce, lines on 1-hour chart, 3+ touches | -31.9% | -45.6%, -23.8%, -37.0%, -21.1% | 0 of 4 | -0.73% | 956 | 6 of 24 | -0.77% (305) / -0.40% (299) / -0.97% (352) |
| Uptrend-line bounce, lines on 4-hour chart, 2+ touches | -34.2% | -29.6%, -39.8%, -37.1%, -30.4% | 0 of 4 | -0.73% | 1085 | 5 of 24 | -0.97% (340) / -0.89% (329) / -0.42% (416) |
| Uptrend-line bounce, lines on 4-hour chart, 3+ touches | -34.2% | -29.6%, -39.8%, -37.1%, -30.4% | 0 of 4 | -0.73% | 1085 | 5 of 24 | -0.97% (340) / -0.89% (329) / -0.42% (416) |
| Support zone bounce, lines on 4-hour chart, 2+ touches | -34.9% | -38.4%, -34.6%, -43.9%, -22.8% | 0 of 4 | -0.71% | 1010 | 2 of 24 | -0.56% (297) / -0.89% (307) / -0.68% (406) |
| Uptrend-line bounce, lines on 1-hour chart, 2+ touches | -38.6% | -50.5%, -38.2%, -38.2%, -27.3% | 0 of 4 | -0.75% | 1099 | 4 of 23 | -0.88% (339) / -0.80% (318) / -0.62% (442) |
| Uptrend-line bounce, lines on 1-hour chart, 3+ touches | -38.6% | -50.5%, -38.2%, -38.2%, -27.3% | 0 of 4 | -0.75% | 1099 | 4 of 23 | -0.88% (339) / -0.80% (318) / -0.62% (442) |
