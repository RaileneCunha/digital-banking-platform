import pytest
from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository
from app.repositories.bank_account_repository import BankAccountRepository
from app.repositories.transaction_repository import TransactionRepository
from app.repositories.in_memory_customer_repository import InMemoryCustomerRepository



def test_customer_repository_is_abstract() -> None:
    """Verify that CustomerRepository cannot be instantiated directly."""
    with pytest.raises(TypeError):
        CustomerRepository()


def test_bank_account_repository_is_abstract() -> None:
    """Verify that BankAccountRepository cannot be instantiated directly."""
    with pytest.raises(TypeError):
        BankAccountRepository()


def  test_transaction_repository_is_abstract() -> None:
    """Verify that TransactionRepository cannot be instantiated directly."""
    with pytest.raises(TypeError):
        TransactionRepository()


def test_in_memory_customer_repository_add() -> None:
    """Verify that a customer can be added to the in-memory repository."""
    repository = InMemoryCustomerRepository()
    customer = Customer(customer_id="C001", name="Maria", email="maria@example.com")
    repository.add(customer)
    retrieved_customer = repository.find_by_id("C001")
    assert retrieved_customer is customer


def test_in_memory_customer_repository_find_nonexistent() -> None:
    """Verify that searching for a nonexistent customer returns None."""
    repository = InMemoryCustomerRepository()
    retrieved_customer = repository.find_by_id("C999")
    assert retrieved_customer is None


def test_in_memory_customer_repository_exists() -> None:
    """Verify that the repository identifies an existing customer."""
    repository = InMemoryCustomerRepository()
    customer = Customer(customer_id="C001", name="Maria", email="maria@example.com")
    repository.add(customer)
    exist = repository.exists("C001")
    assert exist is True


def test_in_memory_customer_repository_exists_nonexistent() -> None:
    """Verify that the repository identifies a nonexistent customer."""
    repository = InMemoryCustomerRepository()
    exist = repository.exists("C999")
    assert exist is False


def test_in_memory_customer_repository_isolation() -> None:
    """Verify that repository instances maintain independent customer storage."""
    repository1 = InMemoryCustomerRepository()
    repository2 = InMemoryCustomerRepository()
    customer = Customer(customer_id="C001", name="Maria", email="maria@example.com")
    repository1.add(customer)
    exists1 = repository1.exists("C001")
    exists2 = repository2.exists("C001")
    assert exists1 is True
    assert exists2 is False