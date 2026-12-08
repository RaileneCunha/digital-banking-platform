from app.customers import customer_exists
from app.models.bank_account import BankAccount
from app.models.customer import Customer


def find_account(accounts: list[BankAccount], account_id: str) -> BankAccount | None:
    """Find an account by ID and return None if not found."""
    for account in accounts:

        if account_id == account.account_id:
            return account
        
    return None


def account_exists(accounts: list[BankAccount], account_id: str) -> bool:
    """Check whether an account with the given ID already exists."""
    result = find_account(accounts, account_id)
    return result is not None


def create_account(accounts: list[BankAccount], customers: list[Customer], account_id: str, customer_id: str) -> bool:
    """Create a bank account for an existing customer and prevent duplicate account IDs."""
    exists = account_exists(accounts, account_id)
    client_exists = customer_exists(customers, customer_id)

    if exists:
        return False
    
    if not client_exists:
        return False
    
    account = BankAccount(account_id, customer_id)
    accounts.append(account)

    return True