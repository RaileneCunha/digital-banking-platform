from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.bank_account import BankAccount
from app.database.models.bank_account import BankAccountORM
from app.repositories.bank_account_repository import BankAccountRepository


class SQLAlchemyBankAccountRepository(BankAccountRepository):
    """Implement bank account persistence using SQLAlchemy."""
    def __init__(self, session: Session) -> None:
        """Implement bank account persistence using SQLAlchemy."""
        self._session = session

    def add(self, account: BankAccount) -> None:
        """Add a bank account to the database session."""
        bankaccount_orm = BankAccountORM(account_id=account.account_id,
                                   customer_id=account.customer_id,
                                   balance=account.balance)
        self._session.add(bankaccount_orm)

    def find_by_id(self, account_id: str) -> BankAccount | None:
        """Retrieve a bank account by its unique identifier."""
        bankaccount_orm = self._session.get(BankAccountORM, account_id)
        if bankaccount_orm is None:
            return None
        bankaccount = BankAccount.restore(account_id=bankaccount_orm.account_id,
                                          customer_id=bankaccount_orm.customer_id,
                                          balance=bankaccount_orm.balance)
        return bankaccount

    def exists(self, account_id: str) -> bool:
        bankaccount = self.find_by_id(account_id)
        return bankaccount is not None

    def find_by_customer_id(self, customer_id:str) -> list[BankAccount]:
        """Retrieve all bank accounts belonging to a customer."""
        statement = select(BankAccountORM).where(
        BankAccountORM.customer_id == customer_id
)
        accounts_orm = self._session.scalars(statement).all()
        accounts = []
        for account_orm in accounts_orm:
            result = BankAccount.restore(account_id=account_orm.account_id,
                                    customer_id=account_orm.customer_id,
                                    balance=account_orm.balance)
            accounts.append(result)
        return accounts

    def update(self, account: BankAccount) -> None:
        """Update the balance of an existing bank account."""
        account_orm = self._session.get(BankAccountORM, account.account_id)
        if account_orm is None:
            raise ValueError("Account not found")
        account_orm.balance = account.balance