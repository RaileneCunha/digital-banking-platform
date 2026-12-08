from app.models.customer import Customer

def test_customer_initialization():
    """Verify that customer attributes are initialized correctly."""
    customer = Customer("C001", "Maria", "maria@email.com")
    assert customer.customer_id == "C001"
    assert customer.name == "Maria"
    assert customer.email == "maria@email.com"


def test_update_email():
    """Verify that the customer's email is updated correctly."""
    customer = Customer("C001", "Maria", "maria@email.com")
    customer.update_email("maria@teste.com")
    assert customer.email == "maria@teste.com"