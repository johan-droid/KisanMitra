from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.services.market_service import market_service

router = APIRouter()


@router.get("/prices")
async def get_market_prices(
    state: Optional[str] = Query(None),
    district: Optional[str] = Query(None),
    commodity: Optional[str] = Query(None),
    limit: int = Query(50, ge=1, le=100)
):
    """Get market prices with optional filters"""
    try:
        prices = await market_service.get_market_prices(
            state=state,
            district=district,
            commodity=commodity,
            limit=limit
        )
        return {
            "prices": prices,
            "total": len(prices),
            "filters": {
                "state": state,
                "district": district,
                "commodity": commodity
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/trends/{commodity}")
async def get_price_trends(
    commodity: str,
    state: Optional[str] = Query(None),
    days: int = Query(30, ge=1, le=90)
):
    """Get price trends for a commodity"""
    try:
        trends = await market_service.get_price_trends(
            commodity=commodity,
            state=state,
            days=days
        )
        return {
            "commodity": commodity,
            "state": state,
            "trends": trends,
            "days": days
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/markets")
async def get_markets_list(
    state: Optional[str] = Query(None)
):
    """Get list of markets"""
    try:
        markets = await market_service.get_markets_list(state=state)
        return {
            "markets": markets,
            "total": len(markets),
            "state_filter": state
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/compare/{commodity}")
async def compare_prices(
    commodity: str,
    state: Optional[str] = Query(None),
    limit: int = Query(10, ge=1, le=20)
):
    """Compare prices across different markets for a commodity"""
    try:
        prices = await market_service.get_market_prices(
            state=state,
            commodity=commodity,
            limit=limit
        )
        
        # Sort by modal price
        sorted_prices = sorted(prices, key=lambda x: x.get("modal_price", 0))
        
        return {
            "commodity": commodity,
            "state": state,
            "comparison": sorted_prices,
            "lowest": sorted_prices[0] if sorted_prices else None,
            "highest": sorted_prices[-1] if sorted_prices else None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
