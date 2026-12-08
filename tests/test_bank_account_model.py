import pytest

from app.models.bank_account import BankAccount

def test_bank_account_initialization():
    """Verify that bank account attributes are initialized correctly."""
    account = BankAccount("A001", "C001")
    assert account.account_id == "A001"
    assert account.customer_id == "C001"
    assert account.balance == 0.0
    assert account.history == []


def test_deposit():
    """Verify that a deposit updates the balance and transaction history."""
    account = BankAccount("A001", "C001")
    result = account.deposit(500.00)
    assert result == True
    assert account.balance == 500.00
    assert account.history == [{"type": "deposit",
                                "amount": 500.00}]


def test_withdraw():
    """Verify that a withdrawal updates the balance and transaction history."""
    account = BankAccount("A001", "C001")
    result = account.deposit(500.00)
    result = account.withdraw(200.00)
    assert result == True
    assert account.balance == 300.00
    assert len(account.history) == 2
    assert account.history[-1] == {"type": "withdrawal",
                                "amount": 200.00}


def test_withdraw_insufficient_balance():
    """Verify that withdrawals exceeding the available balance are rejected."""
    account = BankAccount("A001", "C001")
    result = account.deposit(500.00)
    result = account.withdraw(800.00)
    assert result == False
    assert account.balance == 500.00
    assert len(account.history) == 1


def test_invalid_deposit():
    """Verify that invalid deposits are rejected without modifying the account."""
    account = BankAccount("A001", "C001")
    result = account.deposit(-100.00)
    assert result == False
    assert account.balance == 0.0
    assert account.history == []


def test_get_balance():
    """Verify that the available account balance is returned correctly."""
    account = BankAccount("A001", "C001")
    result = account.deposit(500.00)
    result = account.get_balance()
    assert result == 500.00


def test_account_independence():
    """Verify that bank accounts maintain independent balances and histories."""
    account1 = BankAccount("A001", "C001")
    account2 = BankAccount("A002", "C002")
    result = account1.deposit(500.00)
    assert account1.balance == 500.00
    assert account2.balance == 0.0
    assert len(account1.history) == 1
    assert account2.history == []


def test_balance_is_read_only():
    """Verify that the account balance cannot be modified directly."""
    account = BankAccount("A001", "C001")
    with pytest.raises(AttributeError):
        account.balance = 5000.00
    assert account.balance == 0.0
