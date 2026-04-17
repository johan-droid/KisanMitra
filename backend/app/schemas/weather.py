from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class WeatherData(BaseModel):
    station_id: str
    station_name: str
    state: str
    district: str
    temperature: float
    humidity: float
    wind_speed: float
    wind_direction: str
    rainfall: float = 0.0
    weather_code: str
    weather_description: str
    observation_time: datetime
    
    class Config:
        from_attributes = True


class ForecastData(BaseModel):
    date: str
    max_temp: float
    min_temp: float
    weather_code: str
    weather_description: str
    rainfall: float = 0.0


class WeatherResponse(BaseModel):
    current: WeatherData
    forecast: List[ForecastData]
    data_fetched_at: datetime


class WeatherAlert(BaseModel):
    alert_type: str
    severity: str
    title: str
    description: str
    effective_from: datetime
    effective_until: Optional[datetime]
