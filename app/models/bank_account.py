from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from app.models.transaction_history import TransactionHistory

class BankAccount:
    """Represent a bank account in the banking system."""
    def __init__(self, account_id: str, customer_id: str) -> None:
        """Initialize a bank account with an empty transaction history."""
        self.account_id = account_id
        self.customer_id = customer_id
        self.__balance = Decimal("0.00")
        self.__history = TransactionHistory()

    @classmethod
    def restore(cls, account_id: str, customer_id: str, balance: Decimal) -> "BankAccount":
        """Restore a bank account from persisted data."""
        if not balance.is_finite() or balance < 0:
            raise ValueError("Invalid balance")
        account = cls(account_id, customer_id)
        account.__balance = balance
        return account

    @property
    def balance(self) -> Decimal:
        """Return the current account balance."""
        return self.__balance

    @property
    def history(self) -> list:
        """Return an independent copy of the transaction history."""
        return self.__history.get_transactions()

    def __normalize_amount(self, amount: Decimal) -> Decimal | None:
        """Validate and normalize a monetary amount to two decimal places."""
        if not amount.is_finite() or amount <= 0:
            return None
        try:
            amount = amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        except InvalidOperation:
            return None
        if amount <= 0:
            return None
        return amount

    def deposit(self, amount: Decimal) -> bool:
        """Process a deposit and register the transaction."""
        amount = self.__normalize_amount(amount)
        if amount is None:
            return False
        self.__balance += amount
        self.__history.register_transaction("deposit", amount)
        return True

    def withdraw(self, amount: Decimal) -> bool:
        """Process a withdrawal and register the transaction."""
        amount = self.__normalize_amount(amount)
        if amount is None:
            return False
        if amount > self.__balance:
            return False
        self.__balance -= amount
        self.__history.register_transaction("withdrawal", amount)
        return True

    def get_balance(self) -> Decimal:
        """Return the available account balance."""
        return self.__balance
        


