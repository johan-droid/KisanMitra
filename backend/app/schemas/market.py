from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class MarketPrice(BaseModel):
    id: int
    state: str
    district: str
    market_name: str
    commodity: str
    variety: Optional[str]
    min_price: float
    max_price: float
    modal_price: float
    arrival_date: str
    unit: str = "Quintal"
    data_fetched_at: datetime
    
    class Config:
        from_attributes = True


class PriceTrend(BaseModel):
    date: str
    min_price: float
    max_price: float
    modal_price: float


class MarketResponse(BaseModel):
    market_name: str
    state: str
    district: str
    commodity: str
    current_price: MarketPrice
    trends: List[PriceTrend]
