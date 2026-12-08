# Weekly review (Claude, Sundays) - how the bot learns

1. Read data/trades.csv (sells carry pnl, reason, held_hours, mfe = best gain reached,
   mae = worst dip, first_stop, trailed), data/equity.csv, config/params.json, config/bounds.json.
2. Report: total value vs $500, vault, trades, win rate, average win vs average loss, biggest win/loss.
3. Exit lessons (the main point). Start with data/after_exit.csv: every sale is watched for 24 hours (bot/afterexit.py).
   "sold too early" = price rose one risk unit (R, the first stop distance) before falling one; "good exit" = it fell
   first; "about right" = neither. Report the counts and the average missed gain on early exits. Also look at
   lab/live-after-exit.csv and the "Sold too early" column in lab/backtest/README.md for the lab strategies.
   Do the same for buys with data/entry_check.csv (good timing / bought late / could have waited; bot/entrycheck.py).
   - Winners that gave back a lot (mfe much bigger than final gain) -> trailing stop may be too loose or start too late.
   - Losers that were stopped and then would have worked (look at later prices) -> starting stop may be too tight.
   - Time stops: did they save money or cut trades that later ran?
   Test any idea by replaying the logged trades and the 15-minute bars before changing anything.
4. Changes:
   - Need 20+ closed trades in total before any setting changes. Before that, report only.
   - Small change (within 20% of the current value and inside bounds.json): edit config/params.json,
     add a dated line to docs/changelog.md explaining why in plain English, commit to main.
   - Bigger change: put it on a branch review/YYYY-MM-DD with a pull request into main for Brandon to approve.
   - Never change start_cash, vault_share, floor, fee or slippage. Never touch code or workflows. Never edit the ledger.
5. Strategy lab (docs/lab.md): read lab/backtest/README.md, lab/live-summary.json and lab/changes.json (the daily
   lab job adds and retires strategies on its own). Report the top 3 and how
   strategy A (the contest bot's rules) ranks. If a strategy meets every condition in docs/lab.md "How a strategy
   earns a switch", open a pull request on branch review/YYYY-MM-DD-lab that changes config/params.json (and, if
   needed, the entry rule) to that strategy, with the numbers in plain English. Never switch without Brandon's yes.
6. Finish with a 3-line summary for Brandon's phone: value and change this week, the main lesson, what changed (or PR link).
