import pytest
from decimal import Decimal
from app.banking import (
    calculate_total_deposits,
    calculate_total_withdrawals
)
from app.models.bank_account import BankAccount

@pytest.fixture
def account() -> BankAccount:
    """Provide a sample bank account for testing."""
    result = BankAccount("A001", "C001")
    return result


def test_calculate_total_deposits(account: BankAccount) -> None:
    """Verify that only deposit transactions are included in the total."""
    account.deposit(Decimal("500.00"))
    account.withdraw(Decimal("200.00"))
    account.deposit(Decimal("350.00"))
    total = calculate_total_deposits(account.history)
    assert total == Decimal("850.00")


def test_calculate_total_withdrawals(account: BankAccount) -> None:
    """Verify that only withdrawal transactions are included in the total."""
    account.deposit(Decimal("1000.00"))
    account.withdraw(Decimal("200.00"))
    account.withdraw(Decimal("350.00"))
    total = calculate_total_withdrawals(account.history)
    assert total == Decimal("550.00")


