import copy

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


def register_transaction(history: list, transaction_type: str, amount: float) -> None:
    """Register a financial transaction."""
    transaction = {"type": transaction_type, "amount": amount}
    history.append(transaction)

    
def get_statement(history: list) -> list:
    """Return a copy of the transaction history."""
    return copy.deepcopy(history)


def calculate_total_deposits(history: list) -> float:
    """Calculate the total amount of deposits."""
    total = 0.0

    for transaction in history:
        if transaction["type"] == "deposit":
            total += transaction["amount"]

    return total 


def calculate_total_withdrawals(history: list) -> float:
    """Calculate the total amount of withdrawals."""
    total = 0.0

    for transaction in history:
        if transaction["type"] == "withdrawal":
            total += transaction["amount"]

    return total


def deposit_to_account(account: dict, amount: float) -> bool:
    """Process a deposit and update the account balance and history."""
    is_valid = validate_deposit(amount)

    if not is_valid:
        return False

    account["balance"] = deposit(account["balance"], amount)

    register_transaction(account["history"], "deposit", amount)

    return True


def withdraw_from_account(account: dict, amount: float) -> bool:
    """Process a withdrawal and update the account balance and history."""
    is_valid = validate_withdrawal(account["balance"], amount)

    if not is_valid:
        return False

    account["balance"] = withdraw(account["balance"], amount) 
    register_transaction(account["history"], "withdrawal", amount)

    return True


