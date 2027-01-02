import pytest
from decimal import Decimal
from unittest.mock import MagicMock
from sqlalchemy.orm import Session
from app.models.bank_account import BankAccount
from app.database.models.bank_account import BankAccountORM
from app.repositories.sqlalchemy_bank_account_repository import SQLAlchemyBankAccountRepository


def test_add_bank_account() -> None:
    """Verify that a bank account is added to the session without committing."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    account = BankAccount(account_id="A001", customer_id="C001")
    repository.add(account)
    session.add.assert_called_once()
    session.commit.assert_not_called()


def test_find_existing_bank_account() -> None:
    """Verify that an existing bank account is retrieved from the repository."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    account_orm = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    session.get.return_value = account_orm
    account = repository.find_by_id("A001")
    assert isinstance(account, BankAccount)
    assert account.account_id == "A001"
    assert account.customer_id == "C001"
    assert account.balance == Decimal("2500.00")
    assert len(account.history) == 0


def test_find_nonexistent_bank_account() -> None:
    """Verify that searching for a nonexistent bank account returns None."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    session.get.return_value = None
    account = repository.find_by_id("A999")
    assert account is None


def test_bank_account_mapping() -> None:
    """Verify that bank account domain data is correctly mapped to the ORM model."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    account = BankAccount.restore(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    repository.add(account)
    account_orm = session.add.call_args.args[0]
    assert isinstance(account_orm, BankAccountORM)
    assert account_orm.account_id == "A001"
    assert account_orm.customer_id == "C001"
    assert account_orm.balance == Decimal("2500.00")


def test_exists_returns_true() -> None:
    """Verify that exists returns True for an existing bank account."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    account_orm = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    session.get.return_value = account_orm
    result = repository.exists("A001")
    assert result is True


def test_exists_returns_false() -> None:
    """Verify that exists returns False for a nonexistent bank account."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    session.get.return_value = None
    result = repository.exists("A999")
    assert result is False


def test_find_accounts_by_customer_id() -> None:
    """Verify that all bank accounts belonging to a customer are retrieved."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    account1_orm = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    account2_orm = BankAccountORM(account_id="A002", customer_id="C001", balance=Decimal("1500.00"))
    session.scalars.return_value.all.return_value = [account1_orm, account2_orm]
    accounts = repository.find_by_customer_id("C001")
    assert len(accounts) == 2
    assert isinstance(accounts[0], BankAccount)
    assert isinstance(accounts[1], BankAccount)
    assert accounts[0].account_id == "A001"
    assert accounts[0].customer_id == "C001"
    assert accounts[0].balance == Decimal("2500.00")
    assert accounts[1].account_id == "A002"
    assert accounts[1].customer_id == "C001"
    assert accounts[1].balance == Decimal("1500.00")


def test_find_accounts_by_customer_id_empty() -> None:
    """Verify that searching for a customer without accounts returns an empty list."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    session.scalars.return_value.all.return_value = []
    accounts = repository.find_by_customer_id("C999")
    assert accounts == []


def test_update_bank_account() -> None:
    """Verify that an existing bank account balance is updated without committing."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    account_orm = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    account = BankAccount.restore(account_id="A001", customer_id="C001", balance=Decimal("3000.00"))
    session.get.return_value = account_orm
    repository.update(account)
    assert account_orm.balance == Decimal("3000.00")
    session.add.assert_not_called()
    session.commit.assert_not_called()


def test_update_nonexistent_bank_account() -> None:
    """Verify that updating a nonexistent bank account raises ValueError."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyBankAccountRepository(session)
    account = BankAccount(account_id="A999", customer_id="C001")
    session.get.return_value = None
    with pytest.raises(ValueError):
        repository.update(account)
