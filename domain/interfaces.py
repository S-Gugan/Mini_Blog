
from abc import ABC, abstractmethod
from typing import Optional, List
from .models import User, Post

class UserRepository(ABC):
    """Interface for User database operations."""
    
    @abstractmethod
    async def get_by_username(self, username: str) -> Optional[User]:
        pass

    @abstractmethod
    async def create(self, user: User) -> User:
        pass

class PostRepository(ABC):
    """Interface for Post database operations."""
    
    @abstractmethod
    async def get_all(self) -> List[Post]:
        pass

    @abstractmethod
    async def create(self, post: Post) -> Post:
        pass