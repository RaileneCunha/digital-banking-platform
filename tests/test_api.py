from fastapi.testclient import TestClient 
from app.api.main import app, accounts
import pytest
from unittest.mock import MagicMock
from sqlalchemy.orm import Session
from app.api.dependencies import get_customer_repository, get_database_session
from app.repositories.in_memory_customer_repository import InMemoryCustomerRepository

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_api_data():
    """Isolate API tests using an in-memory repository and a mocked session."""
    accounts.clear()
    repository = InMemoryCustomerRepository()
    session = MagicMock(spec=Session)
    app.dependency_overrides[get_customer_repository] = lambda: repository
    app.dependency_overrides[get_database_session] = lambda: session
    yield repository, session
    app.dependency_overrides.clear()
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
                               "version": "0.3.0"}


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


def test_register_customer_invalid_email(reset_api_data) -> None:
    """Verify that customer registration rejects invalid email addresses."""
    repository, session = reset_api_data
    customer_data = {
        "customer_id": "C002",
        "name": "Maria",
        "email": "email-invalido"
    }
    response = client.post("/customers", json=customer_data)
    assert response.status_code == 422
    assert repository.exists("C002") is False
    session.commit.assert_not_called()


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


def test_deposit_account() -> None:
    """Verify that a deposit successfully updates the account balance."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    response = client.post("/accounts/A001/deposit", json={"amount": "500.00"})
    assert response.status_code == 200
    assert response.json() == {"account_id": "A001", "customer_id": "C001", "balance": "500.00"}


def test_withdraw_account() -> None:
    """Verify that a withdrawal successfully updates the account balance."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    client.post("/accounts/A001/deposit", json={"amount": "500.00"})
    response = client.post("/accounts/A001/withdraw", json={"amount": "200.00"})
    assert response.status_code == 200
    assert response.json() == {"account_id": "A001", "customer_id": "C001", "balance": "300.00"}


def test_withdraw_insufficient_balance() -> None:
    """Verify that withdrawals exceeding the available balance are rejected."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    client.post("/accounts/A001/deposit", json={"amount": "500.00"})
    response = client.post("/accounts/A001/withdraw", json={"amount": "600.00"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Withdrawal rejected"}
    balance_response = client.get("/accounts/A001/balance")
    assert balance_response.status_code == 200
    assert balance_response.json()["balance"] == "500.00"


def test_deposit_negative_amount() -> None:
    """Verify that deposits with negative amounts are rejected."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    response = client.post("/accounts/A001/deposit", json={"amount": "-50.00"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Deposit rejected"}
    balance_response = client.get("/accounts/A001/balance")
    assert balance_response.status_code == 200
    assert balance_response.json()["balance"] == "0.00"


def test_deposit_amount_rounding() -> None:
    """Verify that deposit amounts are rounded to two decimal places."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    response = client.post("/accounts/A001/deposit", json={"amount": "150.125"})
    assert response.status_code == 200
    assert response.json() == {"account_id": "A001", "customer_id": "C001", "balance": "150.13"}


def test_deposit_account_not_found() -> None:
    """Verify that deposits into nonexistent accounts are rejected."""
    response = client.post("/accounts/A999/deposit", json={"amount": "100.00"})
    assert response.status_code == 404
    assert response.json() == {"detail": "Account not found"}


def test_withdraw_account_not_found() -> None:
    """Verify that withdrawals from nonexistent accounts are rejected."""
    response = client.post("/accounts/A999/withdraw", json={"amount": "100.00"})
    assert response.status_code == 404
    assert response.json() == {"detail": "Account not found"}


def test_deposit_missing_amount() -> None:
    """Verify that deposit requests without an amount are rejected."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    response = client.post("/accounts/A001/deposit", json={})
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"
    balance_response = client.get("/accounts/A001/balance")
    assert balance_response.status_code == 200
    assert balance_response.json()["balance"] == "0.00"


def test_get_account_balance() -> None:
    """Verify that the current account balance is successfully retrieved."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    client.post("/accounts/A001/deposit", json={"amount": "500.00"})
    client.post("/accounts/A001/withdraw", json={"amount": "200.00"})
    balance_response = client.get("/accounts/A001/balance")
    assert balance_response.status_code == 200
    assert balance_response.json() == {"account_id": "A001", "customer_id": "C001", "balance": "300.00"}


def test_get_account_balance_not_found() -> None:
    """Verify that balance requests for nonexistent accounts are rejected."""
    balance_response = client.get("/accounts/A999/balance")
    assert balance_response.status_code == 404
    assert balance_response.json() == {"detail": "Account not found"}


def test_get_account_statement() -> None:
    """Verify that an account statement returns its transaction history."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    client.post("/accounts/A001/deposit", json={"amount": "500.00"})
    client.post("/accounts/A001/withdraw", json={"amount": "200.00"})
    response = client.get("/accounts/A001/statement")
    assert response.status_code == 200
    assert response.json() == {"account_id": "A001",
                               "balance": "300.00",
                               "transactions": [{"type": "deposit", "amount": "500.00"},
                                                 {"type": "withdrawal", "amount": "200.00"}] }


def test_get_account_statement_empty() -> None:
    """Verify that an account without transactions returns an empty statement."""
    customer_data = {
        "customer_id": "C001",
        "name": "Railene",
        "email": "railene@email.com"
    }
    client.post("/customers", json=customer_data)
    account_data = {
        "account_id" : "A001",
        "customer_id": "C001",
    }
    client.post("/accounts", json=account_data)
    response = client.get("/accounts/A001/statement")
    assert response.status_code == 200
    assert response.json() == {"account_id": "A001", "balance": "0.00", "transactions": []}


def test_get_account_statement_not_found() -> None:
    """Verify that requesting a statement for a nonexistent account returns 404."""
    response = client.get("/accounts/A999/statement")
    assert response.status_code == 404
    assert response.json() == {"detail": "Account not found"}
