# presentation/schemas.py
from pydantic import BaseModel, Field
from datetime import datetime

# 1. Incoming Data (Validation & Deserialization)
# We use this when a user sends us data to register.
class UserCreate(BaseModel):
    # Field(...) means it is required. We also enforce length limits!
    username: str = Field(..., min_length=3, max_length=30)
    password: str = Field(..., min_length=6, description="Password must be at least 6 characters")

# 2. Outgoing Data (Serialization)
# We use this when we send data BACK to the user. 
class UserResponse(BaseModel):
    id: int
    username: str
    is_active: bool
    # Notice what is MISSING? The hashed_password! We never send that back.

    class Config:
        # This tells Pydantic: "It's okay if the data isn't a dictionary. 
        # You can read it directly from our Domain User model."
        from_attributes = True

# presentation/schemas.py (Add to the bottom)
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

# 1. Incoming Data (What the user sends us)
class PostCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    content: str = Field(..., min_length=10)

# 2. Outgoing Data (What we send back)
class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    author_id: int
    created_at: datetime

    class Config:
        from_attributes = True