import pytest

from app.models.bank_account import BankAccount

def test_bank_account_initialization():
    """Verify that bank account attributes are initialized correctly."""
    account = BankAccount("A001", "C001")
    assert account.account_id == "A001"
    assert account.customer_id == "C001"
    assert account.balance == 0.0
    assert account.history == []

@pytest.mark.parametrize(
    "amount, expected",
    [
        (500.00,  500.00),
        (1500.00, 1500.00),
        (0.01,    0.01)
    ]
)


def test_deposit(amount: float, expected: float):
    """Verify that a deposit updates the balance and transaction history."""
    account = BankAccount("A001", "C001")
    result = account.deposit(amount)
    assert result == True
    assert account.balance == expected
    assert account.history == [{"type": "deposit",
                                "amount": amount}]


@pytest.mark.parametrize(
    "amount, expected",
    [
        (200.00,  300.00),
        (500.00,    0.00),
        (100.00,  400.00)
    ]
)


def test_withdraw(amount: float, expected: float):
    """Verify that a withdrawal updates the balance and transaction history."""
    account = BankAccount("A001", "C001")
    result = account.deposit(500.00)
    result = account.withdraw(amount)
    assert result == True
    assert account.balance == expected
    assert len(account.history) == 2
    assert account.history[-1] == {"type": "withdrawal",
                                "amount": amount}


@pytest.mark.parametrize(
    "amount, expected",
    [
        (800.00,        False),
        (0.00,          False),
        (-100.00,       False),
        (float("inf"),  False),
        (float("-inf"), False),
        (float("nan"),  False)
    ]
)


def test_invalid_withdrawal(amount: float, expected: bool):
    """Verify that invalid withdrawals do not modify the account."""
    account = BankAccount("A001", "C001")
    result = account.deposit(500.00)
    result = account.withdraw(amount)
    assert result == expected
    assert account.balance == 500.00
    assert len(account.history) == 1


@pytest.mark.parametrize(
    "amount, expected",
    [
        (-100.00,       False),
        (-0.01,         False),
        (0.00,          False),
        (float("inf"),  False),
        (float("-inf"), False),
        (float("nan"),  False)
    ]
)


def test_invalid_deposit(amount: float, expected: bool):
    """Verify that invalid deposits are rejected without modifying the account."""
    account = BankAccount("A001", "C001")
    result = account.deposit(amount)
    assert result == expected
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


def test_consecutive_deposits():
    """Verify that consecutive deposits accumulate the account balance."""
    account = BankAccount("A001", "C001")
    account.deposit(500.00)
    account.deposit(300.00)
    assert account.balance == 800.00
    assert len(account.history) == 2


def test_withdraw_from_empty_account():
    """Verify that withdrawals from an empty account are rejected."""
    account = BankAccount("A001", "C001")
    result = account.withdraw(100.00)
    assert result == False
    assert account.balance == 0.00
    assert len(account.history) == 0



def test_history_returns_independent_list() -> None:
    """Verify that external changes do not modify the original transaction history."""
    account = BankAccount("A001","C001")
    account.deposit(500.00)
    statement = account.history
    statement.clear()
    assert len(account.history) == 1


def test_history_returns_independent_transactions() -> None:
    """Verify that external changes do not modify the original transaction data."""
    account = BankAccount("A001","C001")
    account.deposit(500.00)
    statement = account.history
    statement[0]["amount"] = 900.00
    assert account.history[0]["amount"] == 500.00