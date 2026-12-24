from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    """Provide a shared declarative base for all ORM models."""