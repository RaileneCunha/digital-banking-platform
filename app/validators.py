import math


def read_amount(prompt: str) -> float:
    """Read and validate a positive, finite amount from user input."""
    while True:
        try:
            amount = float(input(prompt))

            if not math.isfinite(amount):
                raise ValueError("Amount must be finite!")

            if amount <= 0:
                raise ValueError("Amount must be positive!")
            
            return amount
        
        except ValueError as error:
            print(error)
