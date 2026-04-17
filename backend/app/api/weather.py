from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.services.weather_service import weather_service
from app.schemas.weather import WeatherResponse, WeatherAlert

router = APIRouter()


@router.get("/current/{station_id}", response_model=dict)
async def get_current_weather(station_id: str):
    """Get current weather data for a station"""
    try:
        data = await weather_service.get_current_weather(station_id)
        if "error" in data:
            raise HTTPException(status_code=404, detail=data["error"])
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/forecast/{station_id}")
async def get_weather_forecast(
    station_id: str,
    days: int = Query(7, ge=1, le=14)
):
    """Get weather forecast for a station"""
    try:
        forecast = await weather_service.get_forecast(station_id, days)
        return {
            "station_id": station_id,
            "forecast": forecast
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/alerts/{state}")
async def get_weather_alerts(state: str):
    """Get weather alerts for a state"""
    try:
        alerts = await weather_service.get_weather_alerts(state)
        return {
            "state": state,
            "alerts": alerts
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/combined/{station_id}")
async def get_combined_weather(station_id: str, days: int = Query(7, ge=1, le=14)):
    """Get current weather and forecast combined"""
    try:
        current = await weather_service.get_current_weather(station_id)
        forecast = await weather_service.get_forecast(station_id, days)
        
        if "error" in current:
            raise HTTPException(status_code=404, detail=current["error"])
        
        return {
            "current": current,
            "forecast": forecast
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
