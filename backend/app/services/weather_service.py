import httpx
import feedparser
from typing import Optional, List
from datetime import datetime, timedelta
import redis
import json
from app.core.config import settings

redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)


class WeatherService:
    def __init__(self):
        self.imd_base_url = settings.IMD_BASE_URL
        self.openweather_api_key = settings.OPENWEATHER_API_KEY
        self.cache_ttl = 3600  # 1 hour cache
    
    async def get_current_weather(self, station_id: str) -> dict:
        """Get current weather data from IMD API"""
        cache_key = f"weather:current:{station_id}"
        
        # Try cache first
        cached_data = redis_client.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        
        # If IMD API key is available, use it
        if settings.IMD_API_KEY:
            async with httpx.AsyncClient() as client:
                try:
                    response = await client.get(
                        f"{self.imd_base_url}/weather.php",
                        params={"id": station_id},
                        timeout=30.0
                    )
                    if response.status_code == 200:
                        data = response.json()
                        redis_client.setex(cache_key, self.cache_ttl, json.dumps(data))
                        return data
                except Exception as e:
                    print(f"IMD API error: {e}")
        
        # Fallback to OpenWeatherMap
        if self.openweather_api_key:
            return await self._get_openweather_data(station_id)
        
        return {"error": "No weather API configured"}
    
    async def _get_openweather_data(self, location: str) -> dict:
        """Fallback to OpenWeatherMap API"""
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"https://api.openweathermap.org/data/2.5/weather",
                    params={"q": location, "appid": self.openweather_api_key, "units": "metric"},
                    timeout=30.0
                )
                if response.status_code == 200:
                    data = response.json()
                    return self._transform_openweather_data(data)
            except Exception as e:
                print(f"OpenWeatherMap API error: {e}")
        
        return {"error": "Failed to fetch weather data"}
    
    def _transform_openweather_data(self, data: dict) -> dict:
        """Transform OpenWeatherMap data to our format"""
        return {
            "station_id": str(data.get("id", "")),
            "station_name": data.get("name", ""),
            "state": "",
            "district": "",
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"],
            "wind_direction": str(data["wind"].get("deg", 0)),
            "rainfall": data.get("rain", {}).get("1h", 0.0),
            "weather_code": str(data["weather"][0]["id"]),
            "weather_description": data["weather"][0]["description"],
            "observation_time": datetime.fromtimestamp(data["dt"]).isoformat()
        }
    
    async def get_forecast(self, station_id: str, days: int = 7) -> List[dict]:
        """Get weather forecast"""
        cache_key = f"weather:forecast:{station_id}:{days}"
        
        # Try cache first
        cached_data = redis_client.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        
        # Use OpenWeatherMap for forecast
        if self.openweather_api_key:
            async with httpx.AsyncClient() as client:
                try:
                    response = await client.get(
                        f"https://api.openweathermap.org/data/2.5/forecast",
                        params={"q": station_id, "appid": self.openweather_api_key, "units": "metric"},
                        timeout=30.0
                    )
                    if response.status_code == 200:
                        data = response.json()
                        forecast = self._transform_forecast_data(data, days)
                        redis_client.setex(cache_key, self.cache_ttl, json.dumps(forecast))
                        return forecast
                except Exception as e:
                    print(f"Forecast API error: {e}")
        
        return []
    
    def _transform_forecast_data(self, data: dict, days: int) -> List[dict]:
        """Transform forecast data"""
        forecast = []
        seen_dates = set()
        
        for item in data["list"][:days * 8]:  # 8 forecasts per day (3-hour intervals)
            date = item["dt_txt"].split()[0]
            if date not in seen_dates:
                forecast.append({
                    "date": date,
                    "max_temp": item["main"]["temp_max"],
                    "min_temp": item["main"]["temp_min"],
                    "weather_code": str(item["weather"][0]["id"]),
                    "weather_description": item["weather"][0]["description"],
                    "rainfall": item.get("rain", {}).get("3h", 0.0)
                })
                seen_dates.add(date)
                if len(forecast) >= days:
                    break
        
        return forecast
    
    async def get_weather_alerts(self, state: str) -> List[dict]:
        """Get weather alerts/warnings for a state"""
        cache_key = f"weather:alerts:{state}"
        
        # Try cache first
        cached_data = redis_client.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        
        # This would integrate with IMD warning API
        # For now, return empty list
        alerts = []
        redis_client.setex(cache_key, 1800, json.dumps(alerts))  # 30 min cache
        return alerts


weather_service = WeatherService()
