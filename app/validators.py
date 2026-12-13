from decimal import Decimal, InvalidOperation

def read_amount(prompt: str) -> Decimal:
    """Read and validate a positive, finite amount from user input."""
    while True:
        try:
            amount = Decimal(input(prompt))

            if not amount.is_finite():
                raise ValueError("Amount must be finite!")

            if amount <= 0:
                raise ValueError("Amount must be positive!")
            
            return amount
        
        except (ValueError, InvalidOperation) as error:
            print(error)
