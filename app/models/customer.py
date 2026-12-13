class Customer:
    """Represent a customer in the banking system."""
    def __init__(self, customer_id: str, name: str, email: str) -> None:
        """Initialize a customer with ID, name, and email."""
        self.customer_id = customer_id
        self.name = name
        self.email = email

    def update_email(self, new_email: str) -> None:
        """Update the customer's email address."""
        self.email = new_email 



        