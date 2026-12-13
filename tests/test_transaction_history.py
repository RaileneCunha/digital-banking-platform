from decimal import Decimal
from app.models.transaction_history import TransactionHistory

def test_register_transaction() -> None:
    """Verify that a transaction is registered correctly."""
    history = TransactionHistory()
    history.register_transaction("deposit", Decimal("500.00"))
    transactions = history.get_transactions()
    assert len(transactions) == 1
    assert transactions[0]["type"] == "deposit"
    assert transactions[0]["amount"] == Decimal("500.00")


def test_transaction_history_is_protected() -> None:
    """Verify that external changes do not affect the transaction history."""
    history = TransactionHistory()
    history.register_transaction("deposit", Decimal("500.00"))
    transactions = history.get_transactions()
    transactions[0]["amount"] = Decimal("900.00")
    original = history.get_transactions()
    assert original[0]["amount"] == Decimal("500.00")


def test_transaction_history_independence() -> None:
    """Verify that transaction history instances are independent."""
    history1 = TransactionHistory()
    history2 = TransactionHistory()
    history1.register_transaction("deposit", Decimal("500.00"))
    transactions1 = history1.get_transactions()
    transactions2 = history2.get_transactions()
    assert len(transactions1) == 1
    assert len(transactions2) == 0
