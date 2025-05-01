from __future__ import annotations

import argparse
import uuid
from pathlib import Path

from .ledger import Ledger, Txn, iso_today


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="fbl", description="Family Budget Ledger CLI")
    p.add_argument("--file", "-f", default=str(Path.home() / ".fbl/ledger.json"), help="Path to data store")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_cat = sub.add_parser("budget", help="Set or update a category budget")
    p_cat.add_argument("name")
    p_cat.add_argument("amount", type=float)

    p_txn = sub.add_parser("txn", help="Add a transaction")
    p_txn.add_argument("category")
    p_txn.add_argument("amount", type=float)
    p_txn.add_argument("--date", default=iso_today())
    p_txn.add_argument("--memo", default="")

    p_show = sub.add_parser("show", help="Show budget availability for a category")
    p_show.add_argument("name")

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    ledger = Ledger(Path(args.file))

    if args.cmd == "budget":
        ledger.set_budget(args.name, args.amount)
        ledger.save()
        print(f"Set {args.name} budget to {args.amount:.2f}")
        return 0

    if args.cmd == "txn":
        txn = Txn(id=str(uuid.uuid4())[:8], date=args.date, amount=args.amount, category=args.category, memo=args.memo)
        ledger.add_txn(txn)
        ledger.save()
        print(f"Added txn {txn.id} {txn.amount:.2f} -> {txn.category}")
        return 0

    if args.cmd == "show":
        avail = ledger.available(args.name)
        print(f"{args.name}: available {avail:.2f}")
        return 0

    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

