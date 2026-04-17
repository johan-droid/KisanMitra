from sqlalchemy import create_engine
from app.core.config import settings
from app.core.database import Base, engine
from app.models.user import User
from app.models.weather import WeatherData
from app.models.market import MarketPrice
from app.models.news import NewsArticle

def init_database():
    """Initialize database tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_database()
