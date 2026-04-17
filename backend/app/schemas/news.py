from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class NewsArticle(BaseModel):
    id: int
    title: str
    description: Optional[str]
    link: str
    category: str
    source: str
    language: str
    published_date: Optional[datetime]
    data_fetched_at: datetime
    
    class Config:
        from_attributes = True


class NewsResponse(BaseModel):
    articles: List[NewsArticle]
    total: int
