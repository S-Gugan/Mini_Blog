# main.py
import sys
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from dependency_injector.wiring import inject, Provide

from presentation.schemas import UserCreate, UserResponse, TokenResponse
from presentation.containers import Container
from application.services import UserService
from application.security import create_access_token
from domain.exceptions import UserNotFoundException, InvalidCredentialsException, BlogException

from typing import List
from presentation.schemas import PostCreate, PostResponse
from application.services import PostService
from presentation.dependencies import get_current_user
from domain.models import User

# 1. Initialize FastAPI FIRST
app = FastAPI(title="Mini Blog API")

# 2. Define the Registration Endpoint
@app.post("/users/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
@inject 
async def register_user(
    user_data: UserCreate, 
    user_service: UserService = Depends(Provide[Container.user_service]) 
):
    try:
        new_user = await user_service.register_user(
            username=user_data.username,
            plain_password=user_data.password
        )
        return new_user
    except BlogException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

# 3. Define the Login Endpoint
@app.post("/users/login", response_model=TokenResponse)
@inject
async def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    user_service: UserService = Depends(Provide[Container.user_service])
):
    try:
        user = await user_service.authenticate_user(
            username=form_data.username, 
            plain_password=form_data.password
        )
        access_token = create_access_token(data={"sub": user.username})
        return {"access_token": access_token, "token_type": "bearer"}
    except (UserNotFoundException, InvalidCredentialsException) as e:
        # 401 Unauthorized is the standard for failed logins
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except BlogException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@app.post("/posts/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
@inject
async def create_post(
    post_data: PostCreate,
    # Here is our Bouncer! If the user doesn't have a valid JWT token, 
    # FastAPI stops them here and returns a 401 Unauthorized error.
    current_user: User = Depends(get_current_user), 
    post_service: PostService = Depends(Provide[Container.post_service])
):
    # Because get_current_user succeeded, we know EXACTLY who the author is
    new_post = await post_service.create_new_post(
        title=post_data.title,
        content=post_data.content,
        author_id=current_user.id # We safely grab their ID here!
    )
    return new_post

@app.get("/posts/", response_model=List[PostResponse])
@inject
async def get_all_posts(
    post_service: PostService = Depends(Provide[Container.post_service])
):
    # Notice this endpoint doesn't use get_current_user, so anyone can see the posts!
    return await post_service.get_all_posts()

# 4. Initialize and Wire the Container LAST!
# Python has now read the functions above, so they exist in memory and can be wired.
container = Container()
container.wire(modules=[sys.modules[__name__]])