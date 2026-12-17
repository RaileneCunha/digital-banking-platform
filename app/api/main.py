from fastapi import FastAPI, HTTPException
from app.api.schemas import CustomerRequest, CustomerResponse
from app.customers import create_customer, find_customer
from app.models.customer import Customer


app = FastAPI(title="Digital Banking Platform",
              description="REST API for digital banking operations.",
              version="0.3.0-dev")

customers: list[Customer] = []

@app.get("/health")
def health_check() -> dict:
    """Return the API health status."""
    return {"status": "healthy"}


@app.get("/")
def read_root() -> dict:
    """Return the API welcome message and version."""
    return {"message": "Welcome to Digital Banking Platform!",
            "version": app.version}


@app.post("/customers", response_model=CustomerResponse, status_code=201)
def register_customer(customer: CustomerRequest):
    """Register a new customer."""
    created = create_customer(customers, customer.customer_id, customer.name, customer.email)
    if not created:
        raise HTTPException(
            status_code=409,
            detail="Customer already exists"
        )
    else:
        return find_customer(customers, customer.customer_id)


@app.get("/customers/{customer_id}", response_model=CustomerResponse, status_code=200)
def get_customer(customer_id: str):
    """Retrieve a customer by their identifier."""
    customer = find_customer(customers, customer_id)
    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    return customer
