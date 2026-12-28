from unittest.mock import MagicMock
from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.database.models.customer import CustomerORM
from app.repositories.sqlalchemy_customer_repository import SQLAlchemyCustomerRepository


def test_add_customer() -> None:
    """Verify that a customer is added to the session without committing."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyCustomerRepository(session)
    customer = Customer(customer_id="C001", name="Railene", email="railene@example.com")
    repository.add(customer)
    session.add.assert_called_once()
    session.commit.assert_not_called()


def test_find_existing_customer() -> None:
    """Verify that an existing customer is retrieved from the repository."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyCustomerRepository(session)
    customer_orm = CustomerORM(customer_id="C001", name="Railene", email="railene@example.com")
    session.get.return_value = customer_orm
    customer = repository.find_by_id("C001")
    assert isinstance(customer, Customer)
    assert customer.customer_id == "C001"
    assert customer.name == "Railene"
    assert customer.email == "railene@example.com"


def test_find_nonexistent_customer() -> None:
    """Verify that a nonexistent customer returns None."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyCustomerRepository(session)
    session.get.return_value = None
    customer = repository.find_by_id("C999")
    assert customer is None


def test_customer_mapping() -> None:
    """Verify that customer domain data is correctly mapped to the ORM model."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyCustomerRepository(session)
    customer = Customer(customer_id="C001", name="Railene", email="railene@example.com")
    repository.add(customer)
    customer_orm = session.add.call_args.args[0]
    assert isinstance(customer_orm, CustomerORM)
    assert customer_orm.customer_id == "C001"
    assert customer_orm.name == "Railene"
    assert customer_orm.email == "railene@example.com"


def test_exists_returns_true() -> None:
    """Verify that exists returns True for an existing customer."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyCustomerRepository(session)
    customer_orm = CustomerORM(customer_id="C001", name="Railene", email="railene@example.com")
    session.get.return_value = customer_orm
    result = repository.exists("C001")
    assert result is True


def test_exists_returns_false() -> None:
    """Verify that exists returns False for a nonexistent customer."""
    session = MagicMock(spec=Session)
    repository = SQLAlchemyCustomerRepository(session)
    session.get.return_value = None
    result = repository.exists("C999")
    assert result is False