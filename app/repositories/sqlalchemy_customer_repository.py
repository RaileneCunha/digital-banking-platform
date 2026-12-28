from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.database.models.customer import CustomerORM
from app.repositories.customer_repository import CustomerRepository


class SQLAlchemyCustomerRepository(CustomerRepository):
    """Implement customer persistence using SQLAlchemy."""
    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, customer: Customer) -> None:
        """Add a customer to the database session."""
        customer_orm = CustomerORM(customer_id=customer.customer_id,
                                   name=customer.name,
                                   email=customer.email)
        self._session.add(customer_orm)

    def find_by_id(self, customer_id: str) -> Customer | None:
        """Retrieve a customer by its unique identifier."""
        customer_orm = self._session.get(CustomerORM, customer_id)
        if customer_orm is None:
            return None
        customer = Customer(customer_id=customer_orm.customer_id,
                                name=customer_orm.name,
                                email=customer_orm.email)
        return customer

    def exists(self, customer_id: str) -> bool:
        """Check whether a customer exists."""
        customer = self.find_by_id(customer_id)
        return customer is not None