from pydantic import BaseModel, EmailStr

class CustomerRequest(BaseModel):
    """Represent the customer registration request."""
    customer_id: str
    name: str
    email: EmailStr

class CustomerResponse(BaseModel):
    """Represent the customer response data."""
    customer_id: str
    name: str
    email: EmailStr