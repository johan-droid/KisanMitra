from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class UserCreate(BaseModel):
    phone_number: str = Field(..., pattern=r'^\+?[1-9]\d{9,14}$')
    name: Optional[str] = None
    language: str = "en"
    location_state: Optional[str] = None
    location_district: Optional[str] = None
    preferred_crops: Optional[List[str]] = None


class UserUpdate(BaseModel):
    name: Optional[str] = None
    language: Optional[str] = None
    location_state: Optional[str] = None
    location_district: Optional[str] = None
    preferred_crops: Optional[List[str]] = None


class UserResponse(BaseModel):
    id: int
    phone_number: str
    telegram_id: Optional[str]
    name: Optional[str]
    language: str
    location_state: Optional[str]
    location_district: Optional[str]
    preferred_crops: Optional[List[str]]
    is_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
