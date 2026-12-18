from fastapi import FastAPI, HTTPException
from app.api.schemas import CustomerRequest, CustomerResponse, AccountRequest, AccountResponse
from app.customers import create_customer, find_customer, customer_exists
from app.models.customer import Customer
from app.models.bank_account import BankAccount
from app.accounts import create_account, find_account, account_exists


app = FastAPI(title="Digital Banking Platform",
              description="REST API for digital banking operations.",
              version="0.3.0-dev")

customers: list[Customer] = []
accounts: list[BankAccount] = []

@app.get("/health")
def health_check() -> dict:
    """Return the API health status."""
    return {"status": "healthy"}


@app.get("/")
def read_root() -> dict:
    """Return the API welcome message and version."""
    return {"message": "Welcome to Digital Banking Platform!",
            "version": app.version}


@app.post("/customers", response_model=CustomerResponse, status_code=201)
def register_customer(customer: CustomerRequest):
    """Register a new customer."""
    created = create_customer(customers, customer.customer_id, customer.name, customer.email)
    if not created:
        raise HTTPException(
            status_code=409,
            detail="Customer already exists"
        )
    else:
        return find_customer(customers, customer.customer_id)


@app.get("/customers/{customer_id}", response_model=CustomerResponse, status_code=200)
def get_customer(customer_id: str):
    """Retrieve a customer by their identifier."""
    customer = find_customer(customers, customer_id)
    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    return customer


@app.post("/accounts", response_model=AccountResponse, status_code=201)
def register_account(account: AccountRequest):
    """Register a new bank account."""
    account_ex = account_exists(accounts, account.account_id)
    if account_ex:
        raise HTTPException(
            status_code=409,
            detail="Account already exists"
        )
    customer_ex = customer_exists(customers, account.customer_id)
    if not customer_ex:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    create_account(accounts, customers, account.account_id, account.customer_id)
    return find_account(accounts, account.account_id)



@app.get("/accounts/{account_id}", response_model=AccountResponse, status_code=200)
def get_account(account_id: str):
    """Retrieve a bank accounts by its identifier"""
    account = find_account(accounts, account_id)
    if account is None:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )
    return account

