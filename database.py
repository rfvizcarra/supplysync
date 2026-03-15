from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Point to the local file
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"

# 2. Create the engine (check_same_thread is needed for SQLite + FastAPI)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Create a session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. The base class for our models
Base = declarative_base()
