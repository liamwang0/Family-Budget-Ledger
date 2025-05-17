from pathlib import Path

from src.ledger import Ledger, Txn


def test_budget_and_available(tmp_path: Path):
    store = tmp_path / "data.json"
    l = Ledger(store)
    l.set_budget("groceries", 500)
    l.save()
    assert round(l.available("groceries"), 2) == 500

    l.add_txn(Txn(id="t1", date="2025-01-01", amount=-45.55, category="groceries"))
    l.save()
    assert round(l.available("groceries"), 2) == 454.45


def test_unknown_category(tmp_path: Path):
    l = Ledger(tmp_path / "data.json")
    try:
        l.add_txn(Txn(id="t2", date="2025-01-01", amount=-10, category="rent"))
        assert False, "should raise"
    except ValueError:
        pass

