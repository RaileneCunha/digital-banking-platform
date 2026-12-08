import pytest
from app.banking import (
    get_statement,
    calculate_total_deposits,
    calculate_total_withdrawals
)
from app.models.bank_account import BankAccount

@pytest.fixture
def account() -> BankAccount:
    """Provide a sample bank account for testing."""
    result = BankAccount("A001", "C001")
    return result


def test_get_statement(account: BankAccount) -> None:
    """Verify that the bank statement returns an independent copy of the transaction history."""
    account.deposit(800.00)
    statement = get_statement(account.history)
    assert statement == account.history

    statement[0]["amount"] = 1500.00
    assert account.history[0]["amount"] == 800.00


def test_calculate_total_deposits(account: BankAccount) -> None:
    """Verify that only deposit transactions are included in the total."""
    account.deposit(500.00)
    account.withdraw(200.00)
    account.deposit(350.00)
    total = calculate_total_deposits(account.history)
    assert total == 850.00


def test_calculate_total_withdrawals(account: BankAccount) -> None:
    """Verify that only withdrawal transactions are included in the total."""
    account.deposit(1000.00)
    account.withdraw(200.00)
    account.withdraw(350.00)
    total = calculate_total_withdrawals(account.history)
    assert total == 550.00


