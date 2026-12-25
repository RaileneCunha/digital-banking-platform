from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import String, Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


if TYPE_CHECKING:
    from app.database.models.customer import CustomerORM
    from app.database.models.transaction import TransactionORM

class BankAccountORM(Base):
    """Map bank account data to the accounts database table."""
    __tablename__ = "accounts"

    account_id: Mapped[str] = mapped_column(String(50), primary_key=True)
    customer_id: Mapped[str] = mapped_column(String(50), ForeignKey("customers.customer_id"), nullable=False)
    balance: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    customer: Mapped["CustomerORM"] = relationship(back_populates="accounts")
    transactions: Mapped[list["TransactionORM"]] = relationship(back_populates="account")
