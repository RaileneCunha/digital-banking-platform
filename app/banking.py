from decimal import Decimal

def calculate_total_deposits(history: list) -> Decimal:
    """Calculate the total amount of deposits."""
    total = Decimal("0.00")

    for transaction in history:
        if transaction["type"] == "deposit":
            total += transaction["amount"]

    return total 


def calculate_total_withdrawals(history: list) -> Decimal:
    """Calculate the total amount of withdrawals."""
    total = Decimal("0.00")

    for transaction in history:
        if transaction["type"] == "withdrawal":
            total += transaction["amount"]

    return total



