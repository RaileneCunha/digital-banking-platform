import pytest
from decimal import Decimal

from app.models.bank_account import BankAccount

def test_bank_account_initialization():
    """Verify that bank account attributes are initialized correctly."""
    account = BankAccount("A001", "C001")
    assert account.account_id == "A001"
    assert account.customer_id == "C001"
    assert account.balance == Decimal("0.00")
    assert account.history == []

@pytest.mark.parametrize(
    "amount, expected",
    [
        (Decimal("500.00"),  Decimal("500.00")),
        (Decimal("1500.00"), Decimal("1500.00")),
        (Decimal("0.01"),    Decimal("0.01"))
    ]
)


def test_deposit(amount: Decimal, expected: Decimal):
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
        (Decimal("200.00"),  Decimal("300.00")),
        (Decimal("500.00"),  Decimal("0.00")),
        (Decimal("100.00"),  Decimal("400.00"))
    ]
)


def test_withdraw(amount: Decimal, expected: Decimal):
    """Verify that a withdrawal updates the balance and transaction history."""
    account = BankAccount("A001", "C001")
    result = account.deposit(Decimal("500.00"))
    result = account.withdraw(amount)
    assert result == True
    assert account.balance == expected
    assert len(account.history) == 2
    assert account.history[-1] == {"type": "withdrawal",
                                "amount": amount}


@pytest.mark.parametrize(
    "amount, expected",
    [
        (Decimal("800.00"),  False),
        (Decimal("0.00"),    False),
        (Decimal("-100.00"), False),
        (Decimal("inf"),     False),
        (Decimal("-inf"),    False),
        (Decimal("nan"),     False)
    ]
)


def test_invalid_withdrawal(amount: Decimal, expected: bool):
    """Verify that invalid withdrawals do not modify the account."""
    account = BankAccount("A001", "C001")
    result = account.deposit(Decimal("500.00"))
    result = account.withdraw(amount)
    assert result == expected
    assert account.balance == Decimal("500.00")
    assert len(account.history) == 1


@pytest.mark.parametrize(
    "amount, expected",
    [
        (Decimal("-100.00"), False),
        (Decimal("-0.01"),   False),
        (Decimal("0.00"),    False),
        (Decimal("inf"),     False),
        (Decimal("-inf"),    False),
        (Decimal("nan"),     False)
    ]
)


def test_invalid_deposit(amount: Decimal, expected: bool):
    """Verify that invalid deposits are rejected without modifying the account."""
    account = BankAccount("A001", "C001")
    result = account.deposit(amount)
    assert result == expected
    assert account.balance == Decimal("0.00")
    assert account.history == []


def test_get_balance():
    """Verify that the available account balance is returned correctly."""
    account = BankAccount("A001", "C001")
    result = account.deposit(Decimal("500.00"))
    result = account.get_balance()
    assert result == Decimal("500.00")


def test_account_independence():
    """Verify that bank accounts maintain independent balances and histories."""
    account1 = BankAccount("A001", "C001")
    account2 = BankAccount("A002", "C002")
    account1.deposit(Decimal("500.00"))
    assert account1.balance == Decimal("500.00")
    assert account2.balance == Decimal("0.00")
    assert len(account1.history) == 1
    assert account2.history == []


def test_balance_is_read_only():
    """Verify that the account balance cannot be modified directly."""
    account = BankAccount("A001", "C001")
    with pytest.raises(AttributeError):
        account.balance = Decimal("5000.00")
    assert account.balance == Decimal("0.00")


def test_consecutive_deposits():
    """Verify that consecutive deposits accumulate the account balance."""
    account = BankAccount("A001", "C001")
    account.deposit(Decimal("500.00"))
    account.deposit(Decimal("300.00"))
    assert account.balance == Decimal("800.00")
    assert len(account.history) == 2


def test_withdraw_from_empty_account():
    """Verify that withdrawals from an empty account are rejected."""
    account = BankAccount("A001", "C001")
    result = account.withdraw(Decimal("100.00"))
    assert result == False
    assert account.balance == Decimal("0.00")
    assert len(account.history) == 0



def test_history_returns_independent_list() -> None:
    """Verify that external changes do not modify the original transaction history."""
    account = BankAccount("A001","C001")
    account.deposit(Decimal("500.00"))
    statement = account.history
    statement.clear()
    assert len(account.history) == 1


def test_history_returns_independent_transactions() -> None:
    """Verify that external changes do not modify the original transaction data."""
    account = BankAccount("A001","C001")
    account.deposit(Decimal("500.00"))
    statement = account.history
    statement[0]["amount"] = Decimal("900.00")
    assert account.history[0]["amount"] == Decimal("500.00")


def test_decimal_deposit_precision() -> None:
    """Verify that decimal deposits maintain monetary precision."""
    account = BankAccount("A001","C001")
    account.deposit(Decimal("0.10"))
    account.deposit(Decimal("0.20"))
    assert account.balance == Decimal("0.30")
    assert isinstance(account.balance, Decimal)


def test_deposit_rounding() -> None:
    """Verify that deposits are rounded to two decimal places."""
    account = BankAccount("A001","C001")
    result = account.deposit(Decimal("150.125"))
    assert result == True
    assert account.balance == Decimal("150.13")
    assert account.history[0]["amount"] == Decimal("150.13")


def test_withdraw_rounding() -> None:
    """Verify that withdrawals are rounded to two decimal places."""
    account = BankAccount("A001","C001")
    account.deposit(Decimal("500.00"))
    result = account.withdraw(Decimal("150.125"))
    assert result == True
    assert account.balance == Decimal("349.87")
    assert account.history[-1]["amount"] == Decimal("150.13")


def test_deposit_rounded_to_zero() -> None:
    """Verify that deposits rounded to zero are rejected."""
    account = BankAccount("A001","C001")
    result = account.deposit(Decimal("0.001"))
    assert result == False
    assert account.balance == Decimal("0.00")
    assert len(account.history) == 0


def test_deposit_excessive_amount() -> None:
    """Verify that excessively large deposits are rejected safely."""
    account = BankAccount("A001","C001")
    result = account.deposit(Decimal("1E+100"))
    assert result == False
    assert account.balance == Decimal("0.00")
    assert len(account.history) == 0


def test_restore_bank_account() -> None:
    """Verify that restoring an account preserves its balance without creating transactions."""
    account = BankAccount.restore("A001", "C001", Decimal("2500.00"))
    assert account.account_id == "A001"
    assert account.customer_id == "C001"
    assert account.balance == Decimal("2500.00")
    assert len(account.history) == 0


@pytest.mark.parametrize(
    "balance",
    [
        Decimal("-100.00"),
        Decimal("Infinity"),
        Decimal("nan"),
    ]
)

def test_restore_invalid_balance(balance: Decimal) -> None:
    """Verify that restoring an account rejects invalid balances."""
    with pytest.raises(ValueError):
        BankAccount.restore("A001", "C001", balance)
