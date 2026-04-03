
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class User:
    id: Optional[int]
    username: str
    hashed_password: str
    is_active: bool = True

@dataclass
class Post:
    id: Optional[int]
    title: str
    content: str
    author_id: int
    created_at: datetime