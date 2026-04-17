from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import redis
import os
from dotenv import load_dotenv

load_dotenv()

# Redis connection
redis_client = redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    decode_responses=True
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting KisanMitra API...")
    yield
    # Shutdown
    print("Shutting down KisanMitra API...")

app = FastAPI(
    title="KisanMitra API",
    description="Smart Agricultural Advisory System for Indian Farmers",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:3000")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Check Redis connection
        redis_client.ping()
        return {
            "status": "healthy",
            "redis": "connected",
            "service": "KisanMitra API"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "redis": "disconnected",
            "error": str(e)
        }

# Include routers
from app.api import weather, market, news, users, ml

app.include_router(weather.router, prefix="/api/weather", tags=["weather"])
app.include_router(market.router, prefix="/api/market", tags=["market"])
app.include_router(news.router, prefix="/api/news", tags=["news"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(ml.router, prefix="/api/ml", tags=["ml"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True if os.getenv("DEBUG", "False") == "True" else False
    )
