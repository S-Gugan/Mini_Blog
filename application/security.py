# application/security.py
from passlib.context import CryptContext

import os
import jwt
from datetime import datetime, timedelta

# We use 'bcrypt', which is a very strong, industry-standard hashing algorithm
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Takes a plain text password and returns a scrambled hash."""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Checks if the plain password matches the scrambled hash in our database."""
    return pwd_context.verify(plain_password, hashed_password)

# Grab the secret key we put in our .env file!
SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret")
ALGORITHM = "HS256"

def create_access_token(data: dict) -> str:
    """Creates a JWT token with an expiration time."""
    to_encode = data.copy()
    
    # Set the token to expire in 30 minutes for security
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    
    # Create the token using our secret key
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt