import copy
from decimal import Decimal

class TransactionHistory:
    """Manage bank account transaction history."""
    def __init__(self) -> None:
        """Initialize an empty transaction history."""
        self.__transactions = []

    def register_transaction(self, transaction_type: str, amount: Decimal) -> None:
        """Register a new financial transaction."""
        transaction = {"type": transaction_type,
                       "amount": amount}
        self.__transactions.append(transaction)

    def get_transactions(self) -> list:
        """Return an independent copy of the transaction history."""
        return copy.deepcopy(self.__transactions)
