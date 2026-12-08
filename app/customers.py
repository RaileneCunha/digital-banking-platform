from app.models.customer import Customer

def find_customer(customers: list[Customer], customer_id: str) -> Customer | None:
    """Find a customer by ID and return None if not found."""
    for customer in customers:

        if customer_id == customer.customer_id:
            return customer
        
    return None


def customer_exists(customers: list[Customer], customer_id: str) -> bool:
    """Check whether a customer with the given ID already exists."""
    result = find_customer(customers, customer_id)
    return result is not None


def create_customer(customers: list[Customer], customer_id: str, name: str, email: str) -> bool:
    """Register a new customer and prevent duplicate customer IDs."""
    customer_exist = customer_exists(customers, customer_id)
    if customer_exist:
        return False
    else:
        customer = Customer(customer_id, name, email)

        customers.append(customer)
        return True
    

