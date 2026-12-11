# Support and resistance by Brandon's rules, tested

Run 2026-12-11T19:15:09Z, 2 years (2024-12-11 to 2026-12-11) in four 6-month periods, each starting fresh, trading on the 1-hour chart; lines by docs/sr-rules.md (bot/lab/sr.py). 60 ways, all set before testing: a real edge wins in most of the ways its pattern can be drawn, not in one.

## By pattern

| Pattern | Side | Ways that made money | Steady (3+ of 4 periods) | Median per 6 months | Best way | Best |
|---|---|---|---|---|---|---|
| Resistance zone break | long | 2 of 6 | 1 | -6.8% | Resistance zone break, lines on daily chart, 2+ touches | +1.9% |
| Role-reversal retest | short | 1 of 6 | 0 | -11.4% | Short: Role-reversal retest, lines on daily chart, 3+ touches | +4.6% |
| Downtrend-line break | long | 0 of 6 | 0 | -6.8% | Downtrend-line break, lines on daily chart, 3+ touches | -4.6% |
| Support zone bounce | short | 0 of 6 | 0 | -8.8% | Short: Support zone bounce, lines on daily chart, 3+ touches | -4.8% |
| Resistance zone break | short | 0 of 6 | 0 | -9.3% | Short: Resistance zone break, lines on daily chart, 3+ touches | -4.0% |
| Downtrend-line break | short | 0 of 6 | 0 | -12.3% | Short: Downtrend-line break, lines on 4-hour chart, 3+ touches | -10.7% |
| Uptrend-line bounce | short | 0 of 6 | 0 | -16.8% | Short: Uptrend-line bounce, lines on daily chart, 2+ touches | -5.9% |
| Role-reversal retest | long | 0 of 6 | 0 | -18.8% | Role-reversal retest, lines on daily chart, 3+ touches | -8.8% |
| Support zone bounce | long | 0 of 6 | 0 | -27.9% | Support zone bounce, lines on daily chart, 3+ touches | -11.8% |
| Uptrend-line bounce | long | 0 of 6 | 0 | -32.9% | Uptrend-line bounce, lines on daily chart, 2+ touches | -26.7% |

## Yardsticks: random entries with the same exits

| Yardstick | Per 6 months | Per trade | Trades |
|---|---|---|---|
| Random entries, bounce exit, long | -26.6% | -0.60% | 845 |
| Random entries, bounce exit, short | -14.8% | -0.30% | 826 |
| Random entries, runner exit, long | -16.3% | -0.29% | 869 |
| Random entries, runner exit, short | -23.5% | -0.41% | 901 |

## Every way

| Way | Per 6 months | Periods | Made money | Per trade | Trades | Coins | Bull / Bear / Sideways per trade |
|---|---|---|---|---|---|---|---|
| Short: Role-reversal retest, lines on daily chart, 3+ touches | +4.6% | +11.8%, -5.3%, -1.6%, +13.4% | 2 of 4 | +0.21% | 245 | 12 of 20 | -0.54% (38) / +0.28% (104) / +0.41% (103) |
| Resistance zone break, lines on daily chart, 2+ touches | +1.9% | -20.7%, -2.6%, +21.8%, +9.0% | 2 of 4 | +0.11% | 230 | 12 of 21 | +0.09% (96) / +0.31% (36) / +0.05% (98) |
| Resistance zone break, lines on daily chart, 3+ touches | +1.2% | -5.7%, +3.7%, +3.3%, +3.4% | 3 of 4 | +0.23% | 81 | 6 of 12 | +0.28% (36) / +2.10% (9) / -0.30% (36) |
| Short: Role-reversal retest, lines on daily chart, 2+ touches | -2.3% | -4.8%, -2.9%, +1.4%, -2.9% | 1 of 4 | +0.02% | 505 | 11 of 22 | -0.73% (106) / +0.13% (206) / +0.32% (193) |
| Short: Resistance zone break, lines on daily chart, 3+ touches | -4.0% | -7.8%, -14.4%, +10.6%, -4.5% | 1 of 4 | -0.33% | 139 | 8 of 19 | -1.00% (28) / -0.05% (60) / -0.29% (51) |
| Downtrend-line break, lines on daily chart, 3+ touches | -4.6% | -7.7%, -5.2%, +5.5%, -11.0% | 1 of 4 | -0.07% | 413 | 8 of 24 | -0.29% (108) / +0.14% (125) / -0.09% (180) |
| Short: Support zone bounce, lines on daily chart, 3+ touches | -4.8% | +1.1%, -4.5%, -3.6%, -12.1% | 1 of 4 | -0.48% | 109 | 8 of 16 | -0.93% (46) / +2.25% (14) / -0.84% (49) |
| Short: Uptrend-line bounce, lines on daily chart, 2+ touches | -5.9% | -21.0%, +10.9%, -4.6%, -9.1% | 1 of 4 | -0.09% | 837 | 10 of 23 | -0.30% (285) / +0.16% (227) / -0.07% (325) |
| Short: Uptrend-line bounce, lines on daily chart, 3+ touches | -5.9% | -21.0%, +10.9%, -4.6%, -9.1% | 1 of 4 | -0.09% | 837 | 10 of 23 | -0.30% (285) / +0.16% (227) / -0.07% (325) |
| Downtrend-line break, lines on 4-hour chart, 2+ touches | -6.5% | -50.7%, +21.2%, -17.6%, +21.1% | 2 of 4 | -0.16% | 861 | 6 of 24 | -0.01% (258) / +0.02% (267) / -0.43% (336) |
| Resistance zone break, lines on 4-hour chart, 3+ touches | -6.8% | -29.8%, -10.5%, +20.2%, -6.9% | 1 of 4 | -0.30% | 471 | 11 of 24 | -0.41% (145) / +0.52% (126) / -0.73% (200) |
| Downtrend-line break, lines on daily chart, 2+ touches | -6.8% | -8.1%, -10.5%, +4.5%, -13.2% | 1 of 4 | -0.16% | 422 | 6 of 24 | -0.42% (113) / +0.11% (126) / -0.19% (183) |
| Short: Resistance zone break, lines on daily chart, 2+ touches | -7.3% | -13.8%, -4.8%, +1.3%, -11.8% | 1 of 4 | -0.25% | 304 | 10 of 22 | +0.35% (55) / -0.67% (123) / -0.10% (126) |
| Short: Support zone bounce, lines on 4-hour chart, 3+ touches | -8.2% | +0.2%, -16.6%, -9.6%, -6.8% | 1 of 4 | -0.17% | 628 | 8 of 24 | -0.46% (179) / -0.26% (187) / +0.09% (262) |
| Short: Support zone bounce, lines on daily chart, 2+ touches | -8.8% | -6.7%, -18.2%, +12.3%, -22.7% | 1 of 4 | -0.32% | 381 | 9 of 23 | -1.11% (186) / +0.61% (54) / +0.37% (141) |
| Role-reversal retest, lines on daily chart, 3+ touches | -8.8% | -10.1%, -11.2%, -17.5%, +3.8% | 1 of 4 | -0.71% | 150 | 5 of 15 | -0.28% (66) / -0.51% (27) / -1.31% (57) |
| Short: Resistance zone break, lines on 4-hour chart, 3+ touches | -9.3% | -2.6%, -8.2%, -19.5%, -6.8% | 0 of 4 | -0.18% | 490 | 6 of 24 | -0.05% (123) / -0.26% (156) / -0.20% (211) |
| Downtrend-line break, lines on 4-hour chart, 3+ touches | -10.2% | -50.0%, +20.0%, -16.9%, +6.3% | 2 of 4 | -0.21% | 851 | 6 of 24 | -0.19% (254) / +0.01% (266) / -0.40% (331) |
| Short: Downtrend-line break, lines on 4-hour chart, 3+ touches | -10.7% | +0.5%, -32.7%, +2.9%, -13.6% | 2 of 4 | -0.21% | 808 | 11 of 24 | -0.60% (254) / -0.11% (236) / +0.03% (318) |
| Short: Role-reversal retest, lines on 4-hour chart, 3+ touches | -11.4% | -14.7%, -12.4%, +1.9%, -20.2% | 1 of 4 | -0.18% | 647 | 9 of 24 | -0.35% (168) / -0.20% (218) / -0.06% (261) |
| Short: Support zone bounce, lines on 4-hour chart, 2+ touches | -11.8% | -5.3%, -19.3%, -12.5%, -10.0% | 0 of 4 | -0.19% | 908 | 7 of 24 | -0.49% (290) / +0.11% (246) / -0.15% (372) |
| Support zone bounce, lines on daily chart, 3+ touches | -11.8% | -9.7%, +1.2%, -21.7%, -16.8% | 1 of 4 | -0.58% | 222 | 6 of 20 | +0.02% (44) / -0.18% (92) / -1.32% (86) |
| Short: Downtrend-line break, lines on daily chart, 3+ touches | -11.9% | -33.0%, -12.0%, +4.8%, -7.2% | 1 of 4 | -0.40% | 468 | 6 of 23 | -0.59% (139) / -0.47% (124) / -0.22% (205) |
| Short: Support zone bounce, lines on 1-hour chart, 3+ touches | -12.2% | +2.1%, -30.9%, -8.4%, -11.5% | 1 of 4 | -0.17% | 840 | 12 of 24 | -0.25% (260) / -0.23% (266) / -0.05% (314) |
| Short: Resistance zone break, lines on 1-hour chart, 2+ touches | -12.2% | -13.5%, -26.7%, +6.2%, -14.9% | 1 of 4 | -0.22% | 872 | 7 of 24 | -0.30% (257) / -0.23% (265) / -0.17% (350) |
| Short: Downtrend-line break, lines on 4-hour chart, 2+ touches | -12.3% | -3.6%, -33.0%, +3.1%, -15.6% | 1 of 4 | -0.24% | 822 | 7 of 24 | -0.69% (259) / -0.19% (244) / +0.09% (319) |
| Short: Role-reversal retest, lines on 1-hour chart, 3+ touches | -12.9% | +2.4%, -26.1%, -6.1%, -21.8% | 1 of 4 | -0.20% | 862 | 10 of 24 | -0.18% (261) / -0.11% (261) / -0.28% (340) |
| Short: Downtrend-line break, lines on daily chart, 2+ touches | -13.4% | -33.2%, -20.4%, +4.8%, -4.8% | 1 of 4 | -0.43% | 477 | 6 of 23 | -0.64% (142) / -0.54% (126) / -0.21% (209) |
| Short: Resistance zone break, lines on 1-hour chart, 3+ touches | -14.8% | -3.0%, -19.4%, -11.8%, -25.1% | 0 of 4 | -0.26% | 762 | 8 of 24 | -0.27% (220) / -0.43% (235) / -0.11% (307) |
| Short: Resistance zone break, lines on 4-hour chart, 2+ touches | -15.5% | -20.8%, -21.0%, -5.3%, -15.1% | 0 of 4 | -0.38% | 626 | 9 of 24 | -0.40% (166) / -0.46% (203) / -0.29% (257) |
| Short: Role-reversal retest, lines on 4-hour chart, 2+ touches | -15.9% | -20.5%, -19.2%, -4.4%, -19.4% | 0 of 4 | -0.25% | 848 | 6 of 24 | -0.58% (232) / -0.23% (293) / -0.04% (323) |
| Resistance zone break, lines on 1-hour chart, 2+ touches | -16.6% | -55.5%, -9.6%, -9.2%, +7.9% | 1 of 4 | -0.41% | 940 | 6 of 24 | -0.21% (275) / -0.14% (282) / -0.74% (383) |
| Short: Uptrend-line bounce, lines on 4-hour chart, 2+ touches | -16.8% | -12.4%, -19.2%, -0.0%, -35.4% | 0 of 4 | -0.22% | 1086 | 10 of 23 | -0.58% (341) / -0.04% (326) / -0.06% (419) |
| Short: Uptrend-line bounce, lines on 4-hour chart, 3+ touches | -16.8% | -12.4%, -19.2%, -0.0%, -35.4% | 0 of 4 | -0.22% | 1086 | 10 of 23 | -0.58% (341) / -0.04% (326) / -0.06% (419) |
| Short: Role-reversal retest, lines on 1-hour chart, 2+ touches | -16.9% | -10.0%, -31.2%, -6.0%, -20.3% | 0 of 4 | -0.24% | 996 | 7 of 24 | -0.08% (300) / -0.35% (313) / -0.27% (383) |
| Resistance zone break, lines on 1-hour chart, 3+ touches | -17.0% | -50.6%, -22.8%, +11.2%, -5.7% | 1 of 4 | -0.43% | 822 | 9 of 24 | -0.38% (251) / -0.27% (253) / -0.60% (318) |
| Short: Downtrend-line break, lines on 1-hour chart, 2+ touches | -17.1% | -36.5%, -33.7%, +8.9%, -7.1% | 1 of 4 | -0.33% | 1044 | 4 of 24 | -0.62% (323) / -0.25% (316) / -0.17% (405) |
| Short: Uptrend-line bounce, lines on 1-hour chart, 2+ touches | -18.2% | -11.5%, -41.0%, -9.0%, -11.4% | 0 of 4 | -0.29% | 1156 | 6 of 24 | -0.51% (340) / -0.17% (368) / -0.23% (448) |
| Short: Uptrend-line bounce, lines on 1-hour chart, 3+ touches | -18.2% | -11.5%, -41.0%, -9.0%, -11.4% | 0 of 4 | -0.29% | 1156 | 6 of 24 | -0.51% (340) / -0.17% (368) / -0.23% (448) |
| Role-reversal retest, lines on 1-hour chart, 2+ touches | -18.6% | -24.8%, -13.3%, -26.6%, -9.8% | 0 of 4 | -0.46% | 947 | 7 of 24 | -0.21% (291) / -0.49% (290) / -0.63% (366) |
| Role-reversal retest, lines on daily chart, 2+ touches | -18.8% | -27.9%, -21.1%, -21.9%, -4.4% | 0 of 4 | -0.68% | 384 | 5 of 21 | -0.40% (212) / -1.42% (50) / -0.86% (122) |
| Short: Downtrend-line break, lines on 1-hour chart, 3+ touches | -21.6% | -46.4%, -30.2%, -0.7%, -8.9% | 0 of 4 | -0.38% | 1036 | 5 of 24 | -0.71% (319) / -0.35% (313) / -0.15% (404) |
| Downtrend-line break, lines on 1-hour chart, 2+ touches | -22.2% | -19.3%, -1.7%, -53.2%, -14.8% | 0 of 4 | -0.39% | 1132 | 6 of 24 | -0.24% (344) / -0.63% (359) / -0.32% (429) |
| Role-reversal retest, lines on 1-hour chart, 3+ touches | -22.5% | -37.7%, -21.5%, -20.3%, -10.6% | 0 of 4 | -0.60% | 851 | 8 of 24 | -0.62% (256) / -0.27% (255) / -0.83% (340) |
| Role-reversal retest, lines on 4-hour chart, 2+ touches | -22.7% | -39.6%, +14.9%, -40.9%, -25.3% | 1 of 4 | -0.68% | 784 | 6 of 24 | -0.64% (257) / -0.77% (210) / -0.65% (317) |
| Short: Support zone bounce, lines on 1-hour chart, 2+ touches | -23.4% | -14.3%, -36.0%, -10.6%, -32.5% | 0 of 4 | -0.42% | 1081 | 6 of 24 | -0.60% (342) / -0.59% (325) / -0.13% (414) |
| Downtrend-line break, lines on 1-hour chart, 3+ touches | -24.4% | -12.9%, -19.4%, -48.8%, -16.7% | 0 of 4 | -0.42% | 1127 | 5 of 24 | -0.39% (341) / -0.53% (360) / -0.36% (426) |
| Support zone bounce, lines on daily chart, 2+ touches | -24.5% | -16.5%, -18.8%, -42.0%, -20.7% | 0 of 4 | -0.66% | 572 | 4 of 23 | -0.37% (139) / -0.73% (219) / -0.78% (214) |
| Uptrend-line bounce, lines on daily chart, 2+ touches | -26.7% | -33.6%, -25.6%, -24.3%, -23.2% | 0 of 4 | -0.62% | 836 | 4 of 23 | -0.65% (220) / -0.51% (253) / -0.68% (363) |
| Uptrend-line bounce, lines on daily chart, 3+ touches | -26.7% | -33.6%, -25.6%, -24.3%, -23.2% | 0 of 4 | -0.62% | 836 | 4 of 23 | -0.65% (220) / -0.51% (253) / -0.68% (363) |
| Resistance zone break, lines on 4-hour chart, 2+ touches | -27.0% | -47.0%, -26.8%, -15.4%, -18.7% | 0 of 4 | -0.73% | 653 | 5 of 24 | -0.84% (213) / -0.61% (183) / -0.72% (257) |
| Role-reversal retest, lines on 4-hour chart, 3+ touches | -27.5% | -32.9%, -21.4%, -36.0%, -19.9% | 0 of 4 | -0.84% | 613 | 6 of 24 | -0.98% (202) / -1.05% (149) / -0.61% (262) |
| Support zone bounce, lines on 1-hour chart, 3+ touches | -27.9% | -41.1%, -32.1%, -28.2%, -10.3% | 0 of 4 | -0.70% | 880 | 6 of 24 | -0.85% (272) / -0.74% (277) / -0.54% (331) |
| Uptrend-line bounce, lines on 4-hour chart, 2+ touches | -32.9% | -29.8%, -40.2%, -34.3%, -27.4% | 0 of 4 | -0.72% | 1084 | 5 of 24 | -0.97% (340) / -0.83% (328) / -0.42% (416) |
| Uptrend-line bounce, lines on 4-hour chart, 3+ touches | -32.9% | -29.8%, -40.2%, -34.3%, -27.4% | 0 of 4 | -0.72% | 1084 | 5 of 24 | -0.97% (340) / -0.83% (328) / -0.42% (416) |
| Support zone bounce, lines on 4-hour chart, 3+ touches | -33.2% | -29.2%, -30.5%, -37.4%, -35.8% | 0 of 4 | -0.83% | 679 | 2 of 23 | -0.92% (187) / -1.12% (225) / -0.53% (267) |
| Uptrend-line bounce, lines on 1-hour chart, 2+ touches | -34.4% | -43.0%, -31.4%, -35.7%, -27.3% | 0 of 4 | -0.68% | 1086 | 4 of 24 | -0.67% (329) / -0.79% (314) / -0.60% (443) |
| Uptrend-line bounce, lines on 1-hour chart, 3+ touches | -34.4% | -43.0%, -31.4%, -35.7%, -27.3% | 0 of 4 | -0.68% | 1086 | 4 of 24 | -0.67% (329) / -0.79% (314) / -0.60% (443) |
| Support zone bounce, lines on 1-hour chart, 2+ touches | -38.1% | -50.5%, -22.7%, -50.1%, -29.0% | 0 of 4 | -0.86% | 1066 | 3 of 24 | -1.00% (326) / -1.13% (327) / -0.54% (413) |
| Support zone bounce, lines on 4-hour chart, 2+ touches | -42.7% | -53.3%, -31.5%, -47.4%, -38.7% | 0 of 4 | -0.99% | 945 | 2 of 23 | -1.13% (273) / -1.06% (301) / -0.83% (371) |
