from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


@dataclass
class Category:
    name: str
    budget: float = 0.0


@dataclass
class Txn:
    id: str
    date: str  # ISO date
    amount: float
    category: str
    memo: str = ""


class Ledger:
    def __init__(self, store: Path) -> None:
        self.store = Path(store)
        self.categories: Dict[str, Category] = {}
        self.transactions: List[Txn] = []
        if self.store.exists():
            self._load()

    def _load(self) -> None:
        data = json.loads(self.store.read_text(encoding="utf-8"))
        self.categories = {k: Category(**v) for k, v in data.get("categories", {}).items()}
        self.transactions = [Txn(**t) for t in data.get("transactions", [])]

    def save(self) -> None:
        payload = {
            "categories": {k: asdict(v) for k, v in self.categories.items()},
            "transactions": [asdict(t) for t in self.transactions],
            "updated_at": datetime.utcnow().isoformat(timespec="seconds") + "Z",
        }
        self.store.parent.mkdir(parents=True, exist_ok=True)
        self.store.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def set_budget(self, name: str, amount: float) -> None:
        cat = self.categories.get(name) or Category(name=name)
        cat.budget = float(amount)
        self.categories[name] = cat

    def add_txn(self, txn: Txn) -> None:
        if txn.category not in self.categories:
            raise ValueError(f"Unknown category: {txn.category}")
        self.transactions.append(txn)

    def spent(self, name: str) -> float:
        return sum(t.amount for t in self.transactions if t.category == name and t.amount < 0)

    def available(self, name: str) -> float:
        cat = self.categories.get(name)
        if not cat:
            return 0.0
        return cat.budget + self.spent(name)


def iso_today() -> str:
    return datetime.utcnow().date().isoformat()

