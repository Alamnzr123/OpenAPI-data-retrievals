from sqlalchemy import Column, Integer, String, DateTime, Float, Text
from app.db import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String, index=True)
    hashed_password = Column(String)

class Payload(Base):
    __tablename__ = "payloads"
    id = Column(Integer, primary_key=True, index=True)
    raw_text = Column(Text, nullable=False)
    status = Column(String, nullable=False)
    error_reason = Column(Text, nullable=True)

class BodyRecord(Base):
    __tablename__ = "body_records"
    id = Column(Integer, primary_key=True, index=True)
    payload_id = Column(Integer)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    publish_date = Column(DateTime, nullable=True)  # <-- Change here
    status = Column(String, nullable=False)
    error_reason = Column(Text, nullable=True)