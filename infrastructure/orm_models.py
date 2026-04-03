# infrastructure/orm_models.py
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class UserORM(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)

    # Database Relationship: One User has Many Posts
    # 'back_populates' links this to the 'author' variable in PostORM
    posts = relationship("PostORM", back_populates="author")

class PostORM(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(String)
    # The ForeignKey tells the database that this column links to the 'users' table
    author_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    # Database Relationship: Many Posts belong to One User
    author = relationship("UserORM", back_populates="posts")