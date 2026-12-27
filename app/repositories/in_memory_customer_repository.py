from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository

class InMemoryCustomerRepository(CustomerRepository):
    """Implement customer persistence using in-memory storage."""
    def __init__(self) -> None:
        self._customers: dict[str, Customer] = {}

    def add(self, customer: Customer) -> None:
        self._customers[customer.customer_id] = customer

    def find_by_id(self, customer_id: str) -> Customer | None:
        return self._customers.get(customer_id)

    def exists(self, customer_id: str) -> bool:
        return customer_id in self._customers
