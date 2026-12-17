from fastapi.testclient import TestClient 
from app.api.main import app, customers
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_customers():
    """Reset customer data before and after each test."""
    customers.clear()
    yield
    customers.clear()

def test_health_check() -> None:
    """Verify that the health check endpoint returns a successful response."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_read_root() -> None:
    """Verify that the root endpoint returns the welcome message and version."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Digital Banking Platform!",
                               "version": "0.3.0-dev"}


def test_register_customer() -> None:
    """Verify that a customer is successfully registered."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@example.com"
    }
    response = client.post("/customers", json=customer_data)
    assert response.status_code == 201
    assert response.json() == customer_data


def test_register_duplicate_customer() -> None:
    """Verify that duplicate customer registrations are rejected."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@example.com"
    }
    client.post("/customers", json=customer_data)
    response = client.post("/customers", json=customer_data)
    assert response.status_code == 409
    assert response.json() == {"detail": "Customer already exists"}   


def test_get_customer() -> None:
    """Verify that an existing customer is successfully retrieved."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@example.com"
    }
    client.post("/customers", json=customer_data)
    response = client.get("/customers/C001")
    assert response.status_code == 200
    assert response.json() == customer_data


def test_get_customer_not_found() -> None:
    """Verify that retrieving a nonexistent customer returns an error."""
    response = client.get("/customers/C999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Customer not found"}


def test_register_customer_invalid_email() -> None:
    """Verify that customer registration rejects invalid email addresses."""
    customer_data = {
        "customer_id": "C002",
        "name": "Maria",
        "email": "email-invalido"
    }
    response = client.post("/customers", json=customer_data)
    assert response.status_code == 422
    assert len(customers) == 0
