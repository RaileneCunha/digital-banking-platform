from abc import ABC, abstractmethod
from app.models.customer import Customer

class CustomerRepository(ABC):
    """Define the contract for customer persistence operations."""

    @abstractmethod
    def add(self, customer: Customer) -> None:
        pass

    @abstractmethod
    def find_by_id(self, customer_id: str) -> Customer | None:
        pass

    @abstractmethod
    def exists(self, customer_id: str) -> bool:
        pass