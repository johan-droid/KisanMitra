import httpx
from typing import Optional, List
from datetime import datetime, timedelta
import redis
import json
from app.core.config import settings

redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)


class MarketService:
    def __init__(self):
        self.agmarknet_base_url = settings.AGMARKNET_BASE_URL
        self.data_gov_api_key = settings.DATA_GOV_IN_API_KEY
        self.cache_ttl = 3600  # 1 hour cache
    
    async def get_market_prices(
        self,
        state: Optional[str] = None,
        district: Optional[str] = None,
        commodity: Optional[str] = None,
        limit: int = 50
    ) -> List[dict]:
        """Get market prices from AGMARKNET"""
        cache_key = f"market:prices:{state}:{district}:{commodity}:{limit}"
        
        # Try cache first
        cached_data = redis_client.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        
        # If data.gov.in API key is available, use it
        if self.data_gov_api_key:
            prices = await self._fetch_from_data_gov(state, district, commodity, limit)
        else:
            # Fallback to web scraping or mock data
            prices = await self._fetch_mock_data(state, district, commodity, limit)
        
        redis_client.setex(cache_key, self.cache_ttl, json.dumps(prices))
        return prices
    
    async def _fetch_from_data_gov(
        self,
        state: Optional[str],
        district: Optional[str],
        commodity: Optional[str],
        limit: int
    ) -> List[dict]:
        """Fetch prices from data.gov.in API"""
        async with httpx.AsyncClient() as client:
            try:
                params = {
                    "api-key": self.data_gov_api_key,
                    "format": "json",
                    "limit": limit
                }
                if state:
                    params["state"] = state
                if district:
                    params["district"] = district
                if commodity:
                    params["commodity"] = commodity
                
                response = await client.get(
                    "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070",
                    params=params,
                    timeout=30.0
                )
                if response.status_code == 200:
                    data = response.json()
                    records = data.get("records", [])
                    return self._transform_market_data(records)
            except Exception as e:
                print(f"data.gov.in API error: {e}")
        
        return []
    
    async def _fetch_mock_data(
        self,
        state: Optional[str],
        district: Optional[str],
        commodity: Optional[str],
        limit: int
    ) -> List[dict]:
        """Mock data for development when API is not available"""
        # This would be replaced with actual web scraping in production
        mock_data = [
            {
                "state": state or "Maharashtra",
                "district": district or "Pune",
                "market_name": "Pune",
                "commodity": commodity or "Wheat",
                "variety": "Lokwan",
                "min_price": 2100,
                "max_price": 2350,
                "modal_price": 2225,
                "arrival_date": datetime.now().strftime("%Y-%m-%d"),
                "unit": "Quintal"
            },
            {
                "state": state or "Maharashtra",
                "district": district or "Nashik",
                "market_name": "Nashik",
                "commodity": commodity or "Wheat",
                "variety": "Lokwan",
                "min_price": 2050,
                "max_price": 2300,
                "modal_price": 2175,
                "arrival_date": datetime.now().strftime("%Y-%m-%d"),
                "unit": "Quintal"
            }
        ]
        return mock_data[:limit]
    
    def _transform_market_data(self, records: List[dict]) -> List[dict]:
        """Transform market data to our format"""
        transformed = []
        for record in records:
            transformed.append({
                "state": record.get("State", ""),
                "district": record.get("District", ""),
                "market_name": record.get("Market", ""),
                "commodity": record.get("Commodity", ""),
                "variety": record.get("Variety", ""),
                "min_price": float(record.get("Min_Price", 0)),
                "max_price": float(record.get("Max_Price", 0)),
                "modal_price": float(record.get("Modal_Price", 0)),
                "arrival_date": record.get("Arrival_Date", ""),
                "unit": record.get("Unit", "Quintal")
            })
        return transformed
    
    async def get_price_trends(
        self,
        commodity: str,
        state: Optional[str] = None,
        days: int = 30
    ) -> List[dict]:
        """Get price trends for a commodity"""
        cache_key = f"market:trends:{commodity}:{state}:{days}"
        
        # Try cache first
        cached_data = redis_client.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        
        # Generate mock trend data
        trends = []
        base_price = 2000
        for i in range(days):
            date = (datetime.now() - timedelta(days=days - i - 1)).strftime("%Y-%m-%d")
            variation = (i % 7) * 50  # Weekly pattern
            trends.append({
                "date": date,
                "min_price": base_price - 100 + variation,
                "max_price": base_price + 200 + variation,
                "modal_price": base_price + 50 + variation
            })
        
        redis_client.setex(cache_key, 7200, json.dumps(trends))  # 2 hour cache
        return trends
    
    async def get_markets_list(self, state: Optional[str] = None) -> List[dict]:
        """Get list of markets"""
        cache_key = f"market:list:{state}"
        
        # Try cache first
        cached_data = redis_client.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        
        # Mock market list
        markets = [
            {"state": "Maharashtra", "district": "Pune", "market_name": "Pune"},
            {"state": "Maharashtra", "district": "Nashik", "market_name": "Nashik"},
            {"state": "Maharashtra", "district": "Mumbai", "market_name": "Vashi APMC"},
            {"state": "Karnataka", "district": "Bangalore", "market_name": "Bangalore"},
            {"state": "Gujarat", "district": "Ahmedabad", "market_name": "Ahmedabad"}
        ]
        
        if state:
            markets = [m for m in markets if m["state"] == state]
        
        redis_client.setex(cache_key, 86400, json.dumps(markets))  # 24 hour cache
        return markets


market_service = MarketService()
