def validate_deposit(amount: float) -> bool:
    """Validate whether the deposit amount is positive."""
    return amount > 0

def validate_withdrawal(balance: float, amount: float) -> bool:
    """Validate whether a withdrawal is allowed."""
    return amount > 0 and amount <= balance

def deposit(balance: float, amount: float) -> float:
    """Process a deposit and return the updated balance."""
    if validate_deposit(amount):
        return balance + amount
    
    return balance

def withdraw(balance: float, amount: float) -> float:
    """Process a withdrawal and return the updated balance."""
    if validate_withdrawal(balance, amount):
        return balance - amount
    
    return balance

def get_balance(balance: float) -> float:
    """Return the available balance."""
    return balance

