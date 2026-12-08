import math

class BankAccount:
    """Represent a bank account in the banking system."""
    def __init__(self, account_id: str, customer_id: str) -> None:
        """Initialize a bank account with an empty transaction history."""
        self.account_id = account_id
        self.customer_id = customer_id
        self.balance = 0.0
        self.history = []

    def deposit(self, amount: float) -> bool:
        """Process a deposit and register the transaction."""
        if not math.isfinite(amount) or amount <= 0:
            return False
        self.balance += amount
        self.history.append({"type": "deposit",  
                        "amount": amount})
        return True

    def withdraw(self, amount: float) -> bool:
        """Process a withdrawal and register the transaction."""
        if not math.isfinite(amount) or amount <= 0:
            return False
        if amount > self.balance:
            return False
        self.balance -= amount
        self.history.append({"type": "withdrawal",  
            "amount": amount})
        return True

    def get_balance(self) -> float:
        """Return the available account balance."""
        return self.balance
        


