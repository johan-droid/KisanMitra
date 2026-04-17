from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.core.database import Base


class NewsArticle(Base):
    __tablename__ = "news_articles"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    link = Column(String(1000), unique=True, nullable=False)
    category = Column(String(50), index=True, default="general")
    
    # Additional metadata
    source = Column(String(100), default="PIB")
    language = Column(String(10), default="en")
    
    # Timestamps
    published_date = Column(DateTime(timezone=True))
    data_fetched_at = Column(DateTime(timezone=True), server_default=func.now())
