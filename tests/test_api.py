from fastapi.testclient import TestClient 
from app.api.main import app, customers, accounts
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_api_data():
    """Reset customer and account data before and after each test."""
    customers.clear()
    accounts.clear()
    yield
    customers.clear()
    accounts.clear()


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


def test_register_account() -> None:
    """Verify that a bank account is successfully registered."""
    customer_data = {
        "customer_id": "C001",
        "name": "Maria",
        "email": "maria@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001"
    }
    response = client.post("/accounts", json=account_data)
    assert response.status_code == 201
    assert response.json() == {"account_id": "A001", "customer_id": "C001", "balance": "0.00"}


def test_register_duplicate_account() -> None:
    """Verify that duplicate bank account registrations are rejected."""
    customer_data = {
        "customer_id": "C001",
        "name": "Maria",
        "email": "maria@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001"
    }
    client.post("/accounts", json=account_data)
    response = client.post("/accounts", json=account_data)
    assert response.status_code == 409
    assert response.json() == {"detail": "Account already exists"}
    assert len(accounts) == 1


def test_register_account_customer_not_found() -> None:
    """Verify that account registration rejects nonexistent customers."""
    account_data = {
        "account_id" : "A002",
        "customer_id": "C999"
    }
    response = client.post("/accounts", json=account_data)
    assert response.status_code == 404
    assert response.json() == {"detail": "Customer not found"}
    assert len(accounts) == 0    


def test_get_account() -> None:
    """Verify that an existing bank account is successfully retrieved."""
    customer_data = {
        "customer_id": "C001",
        "name": "Maria",
        "email": "maria@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001"
    }
    client.post("/accounts", json=account_data)
    response = client.get("/accounts/A001")
    assert response.status_code == 200
    assert response.json() == {"account_id": "A001", "customer_id": "C001", "balance": "0.00"}


def test_get_account_not_found() -> None:
    """Verify that retrieving a nonexistent bank account returns an error."""
    response = client.get("/accounts/A999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Account not found"}


def test_register_account_missing_customer_id() -> None:
    """Verify that account registration rejects a missing customer identifier."""
    account_data = {
        "account_id": "A003"
    }
    response = client.post("/accounts", json=account_data)
    assert response.status_code == 422
    assert response.json() ["detail"][0]["type"] == "missing"
    assert len(accounts) == 0


