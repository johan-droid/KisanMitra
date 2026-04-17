from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text
from sqlalchemy.sql import func
from app.core.database import Base


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String(20), unique=True, index=True, nullable=False)
    telegram_id = Column(String(50), unique=True, index=True, nullable=True)
    name = Column(String(100), nullable=True)
    language = Column(String(10), default="en")
    location_state = Column(String(50), nullable=True)
    location_district = Column(String(50), nullable=True)
    preferred_crops = Column(Text, nullable=True)  # JSON string of crop preferences
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
