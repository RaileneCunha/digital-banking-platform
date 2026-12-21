from pydantic import BaseModel, EmailStr
from decimal import Decimal

class CustomerRequest(BaseModel):
    """Represent the customer registration request."""
    customer_id: str
    name: str
    email: EmailStr

class CustomerResponse(BaseModel):
    """Represent the customer response data."""
    customer_id: str
    name: str
    email: EmailStr

class AccountRequest(BaseModel):
    """Represent the bank account registration request."""
    account_id: str
    customer_id: str

class AccountResponse(BaseModel):
    """Represent the bank account response data."""
    account_id: str
    customer_id: str
    balance: Decimal

class TransactionRequest(BaseModel):
    """Represent a financial transaction request."""
    amount: Decimal

class TransactionResponse(BaseModel):
    """Represent a financial transaction response."""
    type: str
    amount: Decimal

class StatementResponse(BaseModel):
    """Represent a bank account statement with its transaction history."""
    account_id: str
    balance: Decimal
    transactions: list[TransactionResponse]