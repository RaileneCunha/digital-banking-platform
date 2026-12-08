import copy
    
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



