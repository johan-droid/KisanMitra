from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from typing import Optional
from app.services.ml_service import ml_service

router = APIRouter()


@router.post("/analyze-image")
async def analyze_crop_image(file: UploadFile = File(...)):
    """Analyze crop image for disease detection"""
    try:
        # Read image data
        image_data = await file.read()
        
        # Validate image
        if len(image_data) > 10 * 1024 * 1024:  # 10MB limit
            raise HTTPException(status_code=400, detail="Image size exceeds 10MB")
        
        # Analyze image
        result = await ml_service.analyze_crop_image(image_data)
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/yield-prediction")
async def predict_crop_yield(
    crop_type: str,
    state: str,
    soil_type: Optional[str] = Query(None),
    historical_yield: Optional[float] = Query(None)
):
    """Predict crop yield based on various factors"""
    try:
        result = await ml_service.predict_crop_yield(
            crop_type=crop_type,
            state=state,
            soil_type=soil_type,
            historical_yield=historical_yield
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/price-prediction")
async def predict_market_price(
    commodity: str,
    state: str,
    days: int = Query(7, ge=1, le=30)
):
    """Predict market price trends"""
    try:
        result = await ml_service.predict_market_price(
            commodity=commodity,
            state=state,
            days=days
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/crop-recommendations")
async def get_crop_recommendations(
    state: str,
    district: str,
    season: str = Query(..., regex="^(Kharif|Rabi|Zaid)$")
):
    """Get crop recommendations based on location and season"""
    try:
        result = await ml_service.get_crop_recommendations(
            state=state,
            district=district,
            season=season
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
