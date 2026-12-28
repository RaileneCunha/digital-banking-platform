from collections.abc import Generator
from sqlalchemy.orm import Session
from fastapi import Depends
from app.repositories.customer_repository import CustomerRepository
from app.repositories.sqlalchemy_customer_repository import SQLAlchemyCustomerRepository


def get_database_session() -> Generator[Session, None, None]:
    """Provide a database session through lazy initialization."""
    from app.database.connection import get_db
    yield from get_db()


def get_customer_repository(session: Session=Depends(get_database_session)) -> CustomerRepository:
    """Provide a customer repository using the database session."""
    instance = SQLAlchemyCustomerRepository(session)
    return instance