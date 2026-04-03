import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base

# 1. Load the environment variables from our .env file
load_dotenv()

# 2. Get the database URL
DATABASE_URL = os.getenv("DATABASE_URL")

# 3. Create the ASYNC engine. This allows our app to handle thousands 
# of requests without waiting for the database to finish one by one.
engine = create_async_engine(DATABASE_URL, echo=True)

# 4. Create a factory for making async database sessions
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

# 5. Base class for our ORM models
Base = declarative_base()