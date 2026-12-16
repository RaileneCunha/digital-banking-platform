from fastapi.testclient import TestClient 
from app.api.main import app

client = TestClient(app)

def test_health_check() -> None:
    """Verify that the health check endpoint returns a successful response."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_read_root() -> None:
    """Verify that the root endpoint returns the welcome message and version."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Digital Banking Platform!",
                               "version": "0.3.0-dev"}