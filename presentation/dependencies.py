# presentation/dependencies.py
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from dependency_injector.wiring import inject, Provide

from application.security import SECRET_KEY, ALGORITHM
from application.services import UserService
from presentation.containers import Container
from domain.models import User
from domain.exceptions import UserNotFoundException

# This tells FastAPI where clients can get a token (our login endpoint)
# It automatically looks for the "Authorization: Bearer <token>" header!
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

@inject
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    user_service: UserService = Depends(Provide[Container.user_service])
) -> User:
    """Validates the JWT token and returns the current logged-in user."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # 1. Decode the token using our secret key
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
            
    except jwt.PyJWTError: # Catches expired or tampered tokens
        raise credentials_exception
        
    try:
        # 2. Fetch the user from the database using our Service
        # Wait, our service currently only has authenticate_user which requires a password.
        # Let's use the repository directly via the service (we'll add a helper method in a moment!)
        user = await user_service.get_user_by_username(username)
        return user
    except UserNotFoundException:
        raise credentials_exception