from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import String, Numeric, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


if TYPE_CHECKING:
    from app.database.models.bank_account import BankAccountORM


class TransactionORM(Base):
    """Map financial transactions to the transactions database table."""
    __tablename__ = "transactions"

    transaction_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    account_id: Mapped[str] = mapped_column(String(50), ForeignKey("accounts.account_id"), nullable=False)
    type: Mapped[str] = mapped_column(String(20), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    account: Mapped["BankAccountORM"] = relationship(back_populates="transactions")