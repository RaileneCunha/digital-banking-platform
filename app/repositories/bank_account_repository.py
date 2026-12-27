from abc import ABC, abstractmethod
from app.models.bank_account import BankAccount

class BankAccountRepository(ABC):
    """Define the contract for bank account persistence operations."""

    @abstractmethod
    def add(self, account: BankAccount) -> None:
        pass

    @abstractmethod
    def find_by_id(self, account_id: str) -> BankAccount | None:
        pass

    @abstractmethod
    def exists(self, account_id: str) -> bool:
        pass

    @abstractmethod
    def find_by_customer_id(self, customer_id: str) -> list[BankAccount]:
        pass

    @abstractmethod
    def update(self, account: BankAccount) -> None:
        pass