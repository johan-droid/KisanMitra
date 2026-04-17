from sqlalchemy import Column, Integer, String, DateTime, Float, Text, JSON
from sqlalchemy.sql import func
from app.core.database import Base


class WeatherData(Base):
    __tablename__ = "weather_data"
    
    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(String(50), index=True)
    station_name = Column(String(100))
    state = Column(String(50), index=True)
    district = Column(String(50))
    
    # Current weather
    temperature = Column(Float)
    humidity = Column(Float)
    wind_speed = Column(Float)
    wind_direction = Column(String(10))
    rainfall = Column(Float, default=0.0)
    weather_code = Column(String(10))
    weather_description = Column(String(100))
    
    # Forecast data (JSON)
    forecast_data = Column(JSON, nullable=True)
    
    # Timestamps
    observation_time = Column(DateTime(timezone=True))
    data_fetched_at = Column(DateTime(timezone=True), server_default=func.now())
