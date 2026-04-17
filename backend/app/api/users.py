from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate, UserResponse

router = APIRouter()


@router.post("/", response_model=UserResponse)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user"""
    # Check if user already exists
    existing_user = db.query(User).filter(User.phone_number == user.phone_number).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User with this phone number already exists")
    
    # Create new user
    db_user = User(
        phone_number=user.phone_number,
        name=user.name,
        language=user.language,
        location_state=user.location_state,
        location_district=user.location_district,
        preferred_crops=",".join(user.preferred_crops) if user.preferred_crops else None
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/phone/{phone_number}", response_model=UserResponse)
async def get_user_by_phone(phone_number: str, db: Session = Depends(get_db)):
    """Get user by phone number"""
    user = db.query(User).filter(User.phone_number == phone_number).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db)
):
    """Update user information"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Update fields if provided
    if user_update.name is not None:
        user.name = user_update.name
    if user_update.language is not None:
        user.language = user_update.language
    if user_update.location_state is not None:
        user.location_state = user_update.location_state
    if user_update.location_district is not None:
        user.location_district = user_update.location_district
    if user_update.preferred_crops is not None:
        user.preferred_crops = ",".join(user_update.preferred_crops)
    
    db.commit()
    db.refresh(user)
    
    return user


@router.post("/{user_id}/telegram")
async def link_telegram(
    user_id: int,
    telegram_id: str,
    db: Session = Depends(get_db)
):
    """Link Telegram account to user"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check if telegram_id is already linked to another user
    existing = db.query(User).filter(User.telegram_id == telegram_id).first()
    if existing and existing.id != user_id:
        raise HTTPException(status_code=400, detail="Telegram ID already linked to another user")
    
    user.telegram_id = telegram_id
    user.is_verified = True
    db.commit()
    db.refresh(user)
    
    return {"message": "Telegram account linked successfully", "user_id": user.id}
