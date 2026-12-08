import pytest
from app.customers import (
    find_customer,
    create_customer,
    customer_exists
)

from app.models.customer import Customer


@pytest.fixture
def customers() -> list[Customer]:
    """Provide an empty customer list for testing."""
    return []


def test_create_customer(customers: list[Customer]) -> None:
    """Verify that a new customer is successfully registered."""
    result = create_customer(customers, "C001", "Maria", "maria@email.com")
    assert result == True
    assert len(customers) == 1
    assert isinstance(customers[0], Customer)


def test_create_duplicate_customer(customers: list[Customer]) -> None:
    """Verify that duplicate customer IDs are rejected."""
    create_customer(customers, "C001", "Maria", "maria@email.com")
    result = create_customer(customers, "C001", "Pedro", "pedro@email.com")
    assert result == False
    assert len(customers) == 1
    assert customers[0].name == "Maria"


def test_find_customer(customers: list[Customer]) -> None:
    """Verify that an existing customer can be found by ID."""
    create_customer(customers, "C001", "Maria", "maria@email.com")
    create_customer(customers, "C002", "Pedro", "pedro@email.com")
    result = find_customer(customers, "C002") 
    assert result is not None
    assert result.name == "Pedro"


def test_find_customer_not_found(customers: list[Customer]) -> None:
    """Verify that searching for a nonexistent customer returns None."""
    create_customer(customers, "C001", "Maria", "maria@email.com")
    result = find_customer(customers, "C999")
    assert result is None


def test_customer_exists(customers: list[Customer]) -> None:
    """Verify that an existing customer is correctly identified."""
    create_customer(customers, "C001", "Maria", "maria@email.com")
    result = customer_exists(customers, "C001")
    assert result == True


def test_customer_not_exists(customers: list[Customer]) -> None:
    """Verify that a nonexistent customer is correctly identified."""
    create_customer(customers, "C001", "Maria", "maria@email.com")
    result = customer_exists(customers, "C999")
    assert result == False