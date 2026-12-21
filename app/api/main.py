from fastapi import FastAPI, HTTPException
from app.api.schemas import CustomerRequest, CustomerResponse, AccountRequest, AccountResponse, TransactionRequest, StatementResponse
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


@app.post("/accounts/{account_id}/deposit",response_model=AccountResponse, status_code=200)
def deposit_account(account_id: str, transaction: TransactionRequest) -> BankAccount:
    """Process a deposit into an existing bank account."""
    account = find_account(accounts, account_id)
    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )
    deposited = account.deposit(transaction.amount)
    if not deposited:
        raise HTTPException(
            status_code=400,
            detail="Deposit rejected"
        )
    return account


@app.post("/accounts/{account_id}/withdraw", response_model=AccountResponse, status_code=200)
def withdraw_account(account_id: str, transaction: TransactionRequest) -> BankAccount:
    """Process a withdrawal from an existing bank account."""
    account = find_account(accounts, account_id)
    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )
    withdraw = account.withdraw(transaction.amount)
    if not withdraw:
        raise HTTPException(
            status_code=400,
            detail="Withdrawal rejected"
        )
    return account


@app.get("/accounts/{account_id}/balance", response_model=AccountResponse, status_code=200)
def get_account_balance(account_id: str) -> BankAccount:
    """Retrieve the current balance of an existing bank account."""
    account = find_account(accounts, account_id)
    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )
    return account


@app.get("/accounts/{account_id}/statement", response_model=StatementResponse, status_code=200)
def get_account_statement(account_id: str) -> dict:
    """Retrieve the transaction statement of an existing bank account."""
    account = find_account(accounts, account_id)
    if not account:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )
    return {"account_id": account.account_id,
            "balance": account.balance,
            "transactions": account.history }
