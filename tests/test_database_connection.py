import pytest
import importlib
from sqlalchemy.orm import Session
from unittest.mock import patch


@pytest.fixture
def database_connection(monkeypatch):
    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_PORT", "5432")
    monkeypatch.setenv("DB_NAME", "digital_banking")
    monkeypatch.setenv("DB_USER", "banking_app")
    monkeypatch.setenv("DB_PASSWORD", "your_password")
    module = importlib.import_module("app.database.connection")
    return importlib.reload(module)


def test_database_engine(database_connection):
    """Verify that the database engine uses PostgreSQL and Psycopg."""
    assert database_connection.engine.url.get_backend_name() == "postgresql"
    assert database_connection.engine.url.get_driver_name() == "psycopg"


def test_database_session(database_connection):
    """Verify that SessionLocal creates a valid database session."""
    db = database_connection.SessionLocal()
    try:
        assert isinstance(db, Session)
    finally:
        db.close()


def test_get_db_closes_session(database_connection):
    """Verify that get_db closes the database session after use."""
    with patch("app.database.connection.SessionLocal") as mock_session:
        db = mock_session.return_value
        generator = database_connection.get_db()
        assert next(generator) is db
        generator.close()
        db.close.assert_called_once()