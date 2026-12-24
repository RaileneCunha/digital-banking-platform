from decimal import Decimal
from app.database.base import Base
from app.database.models.bank_account import BankAccountORM
from app.database.models.customer import CustomerORM
from app.database.models.transaction import TransactionORM


def test_base_metadata() -> None:
    """Verify that all ORM tables are registered in the shared metadata."""
    assert "customers" in Base.metadata.tables
    assert "accounts" in Base.metadata.tables
    assert "transactions" in Base.metadata.tables


def test_customer_mapping() -> None:
    """Verify the customer ORM table mapping and column constraints."""
    table = CustomerORM.__table__
    assert table.name == "customers"
    assert table.columns.keys() == ["customer_id", "name"]
    customer_id_column = table.columns["customer_id"]
    assert customer_id_column.primary_key is True
    assert customer_id_column.type.length == 50
    name_column = table.columns["name"]
    assert name_column.nullable is False
    assert name_column.type.length == 150


def test_customer_instance() -> None:
    """Verify that a customer ORM instance stores its attributes correctly."""
    customer = CustomerORM(customer_id="C001", name="Maria")
    assert customer.customer_id == "C001"
    assert customer.name == "Maria"


def test_bank_account_mapping() -> None:
    """Verify the bank account ORM table mapping and column constraints."""
    table = BankAccountORM.__table__
    assert table.name == "accounts"
    assert table.columns.keys() == ["account_id", "customer_id", "balance"]
    account_id_column = table.columns["account_id"]
    assert account_id_column.primary_key is True
    assert account_id_column.type.length == 50
    customer_column = table.columns["customer_id"]
    assert customer_column.nullable is False
    assert customer_column.type.length == 50
    balance_column = table.columns["balance"]
    assert balance_column.nullable is False
    assert balance_column.type.precision == 15
    assert balance_column.type.scale == 2


def test_bank_account_instance() -> None:
    """Verify that a bank account ORM instance stores its attributes correctly."""
    account = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    assert account.account_id == "A001"
    assert account.customer_id == "C001"
    assert account.balance == Decimal("2500.00")


def test_transaction_mapping() -> None:
    """Verify the transaction ORM table mapping and column constraints."""
    table = TransactionORM.__table__
    assert table.name == "transactions"
    assert table.columns.keys() == ["transaction_id", "account_id", "type", "amount"]
    transaction_id_column = table.columns["transaction_id"]
    assert transaction_id_column.primary_key is True
    assert transaction_id_column.autoincrement is True
    account_id_column = table.columns["account_id"]
    assert account_id_column.nullable is False
    assert account_id_column.type.length == 50
    type_column = table.columns["type"]
    assert type_column.nullable is False
    assert type_column.type.length == 20
    amount_column = table.columns["amount"]
    assert amount_column.nullable is False
    assert amount_column.type.precision == 15
    assert amount_column.type.scale == 2


def test_transaction_instance() -> None:
    """Verify that a transaction ORM instance stores its attributes correctly."""
    transaction = TransactionORM(account_id="A001", type="deposit", amount=Decimal("500.00"))
    assert transaction.account_id == "A001"
    assert transaction.type == "deposit"
    assert transaction.amount == Decimal("500.00")
    assert transaction.transaction_id is None