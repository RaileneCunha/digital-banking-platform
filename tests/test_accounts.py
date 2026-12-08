import pytest
from app.customers import create_customer
from app.accounts import (
    find_account,
    create_account,
    account_exists
)
from app.models.bank_account import BankAccount
from app.models.customer import Customer


@pytest.fixture
def customers() -> list[Customer]:
    """Provide a customer list for account testing."""
    customers = []
    create_customer(customers, "C001", "Maria", "maria@email.com")
    return customers


@pytest.fixture
def accounts() -> list[BankAccount]:
    """Provide an empty account list for testing."""
    return []


def test_create_account(accounts: list[BankAccount], customers: list[Customer]) -> None:
    """Verify that a bank account is successfully created for an existing customer."""
    result = create_account(accounts, customers, "A001", "C001")
    assert result == True
    assert len(accounts) == 1
    assert isinstance(accounts[0], BankAccount)



def test_create_duplicate_account(accounts: list[BankAccount], customers: list[Customer]) -> None:
    """Verify that duplicate account IDs are rejected."""
    create_account(accounts, customers, "A001", "C001")
    result = create_account(accounts, customers, "A001", "C001")
    assert result == False
    assert len(accounts) == 1


def test_create_account_customer_not_found(accounts: list[BankAccount], customers: list[Customer]) -> None:
    """Verify that account creation is rejected for a nonexistent customer."""
    result = create_account(accounts, customers, "A001", "C999")
    assert result == False
    assert len(accounts) == 0


def test_find_account(accounts: list[BankAccount], customers: list[Customer]) -> None:
    """Verify that an existing bank account can be found by ID."""
    create_account(accounts, customers, "A001", "C001")
    create_account(accounts, customers, "A002", "C001")
    result = find_account(accounts, "A002")
    assert result is not None
    assert result.account_id == "A002"


def test_find_account_not_found(accounts: list[BankAccount], customers: list[Customer]) -> None:
    """Verify that searching for a nonexistent account returns None."""
    create_account(accounts, customers, "A001", "C001")
    result = find_account(accounts, "A999")
    assert result is None


def test_account_exists(accounts: list[BankAccount], customers: list[Customer]) -> None:
    """Verify that an existing bank account is correctly identified."""
    create_account(accounts, customers, "A001", "C001")
    result = account_exists(accounts, "A001")
    assert result == True


def test_account_not_exists(accounts: list[BankAccount], customers: list[Customer]) -> None:
    """Verify that a nonexistent bank account is correctly identified."""
    create_account(accounts, customers, "A001", "C001")
    result = account_exists(accounts, "A999")
    assert result == False