from sqlalchemy import Column, Integer, String, DateTime, Float, Text
from sqlalchemy.sql import func
from app.core.database import Base


class MarketPrice(Base):
    __tablename__ = "market_prices"
    
    id = Column(Integer, primary_key=True, index=True)
    state = Column(String(50), index=True)
    district = Column(String(50), index=True)
    market_name = Column(String(100), index=True)
    commodity = Column(String(100), index=True)
    variety = Column(String(100))
    
    # Price data
    min_price = Column(Float)
    max_price = Column(Float)
    modal_price = Column(Float)
    
    # Additional info
    arrival_date = Column(String(20))
    unit = Column(String(20), default="Quintal")
    
    # Timestamps
    data_fetched_at = Column(DateTime(timezone=True), server_default=func.now())
