from abc import ABC, abstractmethod
from decimal import Decimal

class TransactionRepository(ABC):
    """Define the contract for financial transaction persistence operations."""

    @abstractmethod
    def add(self, account_id: str, transaction_type: str, amount: Decimal) -> None:
        pass

    @abstractmethod
    def find_by_account_id(self, account_id: str) -> list[dict]:
        pass