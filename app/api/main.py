from fastapi import FastAPI

app = FastAPI(title="Digital Banking Platform",
              description="REST API for digital banking operations.",
              version="0.3.0-dev")

@app.get("/health")
def health_check() -> dict:
    """Return the API health status."""
    return {"status": "healthy"}

@app.get("/")
def read_root() -> dict:
    """Return the API welcome message and version."""
    return {"message": "Welcome to Digital Banking Platform!",
            "version": app.version}