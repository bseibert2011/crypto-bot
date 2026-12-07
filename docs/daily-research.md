# Daily market check (Claude, once a day)

Goal: give the bot one piece of judgment code can't: is today a day to stand aside, and are
there coins to avoid (hack, delisting, scandal, unlock dump) or favor (real news catalyst)?

1. Read state/universe.json (coins the bot can trade) and the last day of data/equity.csv and data/trades.csv.
2. Search the web for today's crypto news: Bitcoin direction, big liquidations, exchange problems,
   regulation, and news on any coin in the universe.
3. Write config/market_view.json, exactly this shape:
   {"date": "YYYY-MM-DD", "mode": "normal" or "risk_off", "avoid": ["SYM/USD"], "favor": ["SYM/USD"], "note": "one plain sentence"}
   - risk_off only for a clear market-wide danger (crash under way, major exchange failure). Default normal.
   - avoid/favor: at most 5 each, only coins in the universe, each backed by a specific news item.
4. Commit only config/market_view.json to main with message "market view YYYY-MM-DD" and push.
Never edit params, code, workflows or the ledger.
