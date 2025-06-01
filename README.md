# Family Budget Ledger

Simple, local-first CLI to track household budgets, categories, and transactions in a single JSON file. No DB, just your data.

Quickstart
- Add a budget: `python -m src.cli budget groceries 600`
- Add a transaction: `python -m src.cli txn groceries -42.13 --memo "milk & bread"`
- Show availability: `python -m src.cli show groceries`

Data lives by default at `~/.fbl/ledger.json`. Use `-f` to point it elsewhere.
