from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from sqlalchemy.sql import func


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    organization = Column(String)


class SupplyStatus(Base):
    __tablename__ = "supply_statuses"

    id = Column(Integer, primary_key=True, index=True)
    org_name = Column(String)
    category = Column(String)
    status_level = Column(String)
    last_updated = Column(DateTime, server_default=func.now(), onupdate=func.now())
