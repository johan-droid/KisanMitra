from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.services.news_service import news_service

router = APIRouter()


@router.get("/")
async def get_news(
    category: Optional[str] = Query(None),
    limit: int = Query(20, ge=1, le=50)
):
    """Get news articles with optional category filter"""
    try:
        articles = await news_service.fetch_news(category=category, limit=limit)
        return {
            "articles": articles,
            "total": len(articles),
            "category": category
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/agriculture")
async def get_agriculture_news(
    limit: int = Query(20, ge=1, le=50)
):
    """Get agriculture-specific news"""
    try:
        articles = await news_service.get_agriculture_news(limit=limit)
        return {
            "articles": articles,
            "total": len(articles),
            "category": "agriculture"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/schemes")
async def get_scheme_news(
    limit: int = Query(20, ge=1, le=50)
):
    """Get government scheme-related news"""
    try:
        articles = await news_service.get_scheme_news(limit=limit)
        return {
            "articles": articles,
            "total": len(articles),
            "category": "schemes"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
