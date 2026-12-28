from fastapi import FastAPI, HTTPException
from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.api.schemas import CustomerRequest, CustomerResponse, AccountRequest, AccountResponse, TransactionRequest, StatementResponse
from app.models.customer import Customer
from app.models.bank_account import BankAccount
from app.accounts import find_account, account_exists
from app.api.dependencies import get_customer_repository, get_database_session
from app.repositories.customer_repository import CustomerRepository


app = FastAPI(title="Digital Banking Platform",
              description="REST API for digital banking operations.",
              version="0.3.0")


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
def register_customer(customer: CustomerRequest, repository: CustomerRepository=Depends(get_customer_repository), session: Session=Depends(get_database_session)) -> Customer:
    """Register a new customer."""
    exists = repository.exists(customer.customer_id)
    if exists:
        raise HTTPException(
            status_code=409,
            detail="Customer already exists"
        )
    else:
        try:
            new_customer = Customer(customer.customer_id, customer.name, customer.email)
            repository.add(new_customer)
            session.commit()
        except SQLAlchemyError:
            session.rollback()
            raise HTTPException(
                status_code=500,
                detail="Customer registration failed"
            )
    return new_customer


@app.get("/customers/{customer_id}", response_model=CustomerResponse, status_code=200)
def get_customer(customer_id: str, repository: CustomerRepository=Depends(get_customer_repository)) -> Customer:
    """Retrieve a customer by their identifier."""
    customer = repository.find_by_id(customer_id)
    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    return customer


@app.post("/accounts", response_model=AccountResponse, status_code=201)
def register_account(account: AccountRequest, repository: CustomerRepository=Depends(get_customer_repository)) -> BankAccount:
    """Register a new bank account."""
    account_ex = account_exists(accounts, account.account_id)
    if account_ex:
        raise HTTPException(
            status_code=409,
            detail="Account already exists"
        )
    customer_ex = repository.exists(account.customer_id)
    if not customer_ex:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    new_account = BankAccount(account.account_id, account.customer_id)
    accounts.append(new_account)
    return new_account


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
