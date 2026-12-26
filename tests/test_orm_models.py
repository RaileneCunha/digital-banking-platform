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
    assert table.columns.keys() == ["customer_id", "name", "email"]
    customer_id_column = table.columns["customer_id"]
    assert customer_id_column.primary_key is True
    assert customer_id_column.type.length == 50
    name_column = table.columns["name"]
    assert name_column.nullable is False
    assert name_column.type.length == 150
    email_column = table.columns["email"]
    assert email_column.nullable is False
    assert email_column.type.length == 254


def test_customer_instance() -> None:
    """Verify that a customer ORM instance stores its attributes correctly."""
    customer = CustomerORM(customer_id="C001", name="Maria", email="maria@example.com")
    assert customer.customer_id == "C001"
    assert customer.name == "Maria"
    assert customer.email == "maria@example.com"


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


def test_bank_account_foreign_key() -> None:
    """Verify that the bank account references the customer table."""
    table = BankAccountORM.__table__
    column = table.columns["customer_id"]
    foreign_keys = column.foreign_keys
    assert len(foreign_keys) == 1
    for foreign_key in foreign_keys:
        assert foreign_key.target_fullname == "customers.customer_id"


def test_transaction_foreign_key() -> None:
    """Verify that the transaction references the bank account table."""
    table = TransactionORM.__table__
    column = table.columns["account_id"]
    foreign_keys = column.foreign_keys
    assert len(foreign_keys) == 1
    for foreign_key in foreign_keys:
        assert foreign_key.target_fullname == "accounts.account_id"


def test_customer_accounts_relationship() -> None:
    """Verify that a customer can have multiple bank accounts."""
    customer = CustomerORM(customer_id="C001", name="Maria", email="maria@example.com")
    account1 = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    account2 = BankAccountORM(account_id="A002", customer_id="C001", balance=Decimal("1500.00"))
    customer.accounts.append(account1)
    customer.accounts.append(account2)
    assert len(customer.accounts) == 2
    assert account1 in customer.accounts
    assert account2 in customer.accounts


def test_bank_account_customer_relationship() -> None:
    """Verify the bidirectional relationship between a bank account and its customer."""
    customer = CustomerORM(customer_id="C001", name="Maria", email="maria@example.com")
    account = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    customer.accounts.append(account)
    assert account in customer.accounts
    assert account.customer is customer


def test_bank_account_transactions_relationship() -> None:
    """Verify that a bank account can have multiple transactions."""
    account = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    transaction1 = TransactionORM(account_id="A001", type="deposit", amount=Decimal("500.00"))
    transaction2 = TransactionORM(account_id="A001", type="withdraw", amount=Decimal("200.00"))
    account.transactions.append(transaction1)
    account.transactions.append(transaction2)
    assert len(account.transactions) == 2
    assert transaction1 in account.transactions
    assert transaction2 in account.transactions


def test_transaction_account_relationship() -> None:
    """Verify the bidirectional relationship between a transaction and its bank account."""
    account = BankAccountORM(account_id="A001", customer_id="C001", balance=Decimal("2500.00"))
    transaction = TransactionORM(account_id="A001", type="deposit", amount=Decimal("500.00"))
    account.transactions.append(transaction)
    assert transaction in account.transactions
    assert transaction.account is account
