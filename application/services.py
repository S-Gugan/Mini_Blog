# application/services.py
from domain.models import User
from domain.interfaces import UserRepository
from domain.exceptions import UserNotFoundException, InvalidCredentialsException
from application.security import hash_password, verify_password

from domain.models import Post
from domain.interfaces import PostRepository
from datetime import datetime

class UserService:
    # We pass the abstract repository in the __init__. 
    # This means the service doesn't care WHAT database we use, as long as it follows the rules!
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register_user(self, username: str, plain_password: str) -> User:
        """Business logic for creating a new user."""
        # 1. Hash the password for security
        hashed_pwd = hash_password(plain_password)
        
        # 2. Create the User model instance
        new_user = User(id=None, username=username, hashed_password=hashed_pwd)
        
        # 3. Save to database using the abstract method
        return await self.user_repo.create(new_user)

    async def authenticate_user(self, username: str, plain_password: str) -> User:
        """Business logic for logging a user in."""
        # 1. Find the user in the database
        user = await self.user_repo.get_by_username(username)
        if not user:
            # Using our custom exception!
            raise UserNotFoundException(f"User {username} not found.")
            
        # 2. Verify the password
        if not verify_password(plain_password, user.hashed_password):
            raise InvalidCredentialsException("Incorrect password.")
            
        return user
    
    async def get_user_by_username(self, username: str) -> User:
        """Fetches a user by their username for token validation."""
        user = await self.user_repo.get_by_username(username)
        if not user:
            raise UserNotFoundException(f"User {username} not found.")
        return user
    
class PostService:
    def __init__(self, post_repo: PostRepository):
        self.post_repo = post_repo

    async def create_new_post(self, title: str, content: str, author_id: int) -> Post:
        """Business logic for creating a new post."""
        # 1. Create the pure Domain model
        new_post = Post(
            id=None,
            title=title,
            content=content,
            author_id=author_id,
            created_at=datetime.utcnow()
        )
        
        # 2. Save it using the abstract repository
        return await self.post_repo.create(new_post)

    async def get_all_posts(self) -> list[Post]:
        """Fetches all posts."""
        return await self.post_repo.get_all()