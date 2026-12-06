import pytest
from app.banking import (
    deposit,
    withdraw,
    get_balance,
    get_statement,
    validate_deposit,
    deposit_to_account,
    validate_withdrawal,
    register_transaction,
    withdraw_from_account,
    calculate_total_deposits,
    calculate_total_withdrawals
)

@pytest.fixture
def account() -> dict:
    """Provide a sample bank account for testing."""
    return {
    "account_id": "A001",
    "customer_id": "C001",
    "balance": 2500.00,
    "history": []
}


def test_validate_deposit_positive() -> None:
    """Verify that a positive deposit amount is accepted."""
    assert validate_deposit(500.00)
    return 


def test_validate_deposit_negative() -> None:
    """Verify that a negative deposit amount is rejected."""
    assert not validate_deposit(-500.00)


@pytest.mark.parametrize(
    "amount, expected",
    [
        (500.00, True),
        (1500.00, True),
        (0.01, True),
        (0.00, False),
        (-500.00, False),
        (-0.01, False)
    ]
)

def test_validate_deposit(amount: float, expected: bool) -> None:
    """Verify deposit validation for different amounts."""
    assert validate_deposit(amount) == expected

@pytest.mark.parametrize(
    "balance, amount, expected",
    [
        (2500.00, 500.00,  True),
        (2500.00, 2500.00, True),
        (2500.00, 3000.00, False),
        (2500.00, 0.00,    False),
        (2500.00, -100.00, False),
        (0.00,    100.00,  False)
    ]
)

def test_validate_withdrawal(balance: float, amount: float, expected: bool) -> None:
    """Verify withdrawal validation for different balances and amounts."""
    assert validate_withdrawal(balance, amount) == expected


@pytest.mark.parametrize(
    "balance, amount, expected",
    [
        (2500.00, 500.00,  3000.00),
        (0.00,    1000.00, 1000.00),
        (2500.00, -500.00, 2500.00),
        (2500.00,  0.00,   2500.00),
    ]
)


def test_deposit(balance: float, amount: float, expected: float) -> None:
    """Verify that deposits return the correct account balance."""
    assert deposit(balance, amount) == expected


@pytest.mark.parametrize(
    "balance, amount, expected",
    [
        (2500.00, 500.00,  2000.00),
        (2500.00, 2500.00, 0.00),
        (2500.00, 3000.00, 2500.00),
        (2500.00, -100.00, 2500.00),
        (2500.00, 0.00,    2500.00),
        (0.00,    100.00,  0.00),
    ]
)


def test_withdraw(balance: float, amount: float, expected: float) -> None:
    """Verify that withdrawals return the correct account balance."""
    assert withdraw(balance, amount) == expected


def test_deposit_to_account(account: dict) -> None:
    """Verify that a deposit updates the account balance and transaction history."""
    result = deposit_to_account(account, 500.00) 
    assert result == True
    assert account["balance"] == 3000.00
    assert len(account["history"]) == 1
    assert account["history"][0]["type"] == "deposit"
    assert account["history"][0]["amount"] == 500.00
    

def test_withdraw_from_account(account: dict) -> None:
    """Verify that a withdrawal updates the account balance and transaction history."""
    result = withdraw_from_account(account, 750.00)
    assert result == True
    assert account["balance"] == 1750.00
    assert len(account["history"]) == 1
    assert account["history"][0]["type"] == "withdrawal"
    assert account["history"][0]["amount"] == 750.00


def test_deposit_to_account_invalid(account: dict) -> None:
    """Verify that an invalid deposit does not change the account balance or history."""
    result = deposit_to_account(account, -500.00)
    assert result == False
    assert account["balance"] == 2500.00
    assert len(account["history"]) == 0


def test_withdraw_from_account_invalid(account: dict) -> None:
    """Verify that an invalid withdrawal does not change the account balance or history."""
    result = withdraw_from_account(account, 3000.00)
    assert result == False
    assert account["balance"] == 2500.00
    assert len(account["history"]) == 0


def test_register_transaction(account: dict) -> None:
    """Verify that a financial transaction is correctly registered."""
    register_transaction(account["history"], "deposit", 800.00)
    assert len(account["history"]) == 1
    assert account["history"][0]["type"] == "deposit"
    assert account["history"][0]["amount"] == 800.00


def test_get_statement(account: dict) -> None:
    """Verify that the bank statement returns an independent copy of the transaction history."""
    register_transaction(account["history"], "deposit", 800.00)
    statement = get_statement(account["history"])
    assert statement == account["history"]

    statement[0]["amount"] = 1500.00
    assert account["history"][0]["amount"] == 800.00


def test_calculate_total_deposits(account: dict) -> None:
    """Verify that only deposit transactions are included in the total."""
    register_transaction(account["history"], "deposit", 500.00)
    register_transaction(account["history"], "withdrawal", 200.00)
    register_transaction(account["history"], "deposit", 350.00)
    total = calculate_total_deposits(account["history"])
    assert total == 850.00


def test_calculate_total_withdrawals(account: dict) -> None:
    """Verify that only withdrawal transactions are included in the total."""
    register_transaction(account["history"], "deposit", 1000.00)
    register_transaction(account["history"], "withdrawal", 200.00)
    register_transaction(account["history"], "withdrawal", 350.00)
    total = calculate_total_withdrawals(account["history"])
    assert total == 550.00


def test_get_balance(account: dict) -> None:
    """Verify that the correct account balance is returned."""
    balance = get_balance(account["balance"])
    assert balance == 2500.00

    

