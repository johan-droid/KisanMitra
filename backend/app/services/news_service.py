import feedparser
from typing import List, Optional
from datetime import datetime
import redis
import json
from app.core.config import settings

redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)


class NewsService:
    def __init__(self):
        self.pib_rss_url = settings.PIB_RSS_URL
        self.cache_ttl = 7200  # 2 hour cache
    
    async def fetch_news(self, category: Optional[str] = None, limit: int = 20) -> List[dict]:
        """Fetch news from PIB RSS feed"""
        cache_key = f"news:feed:{category}:{limit}"
        
        # Try cache first
        cached_data = redis_client.get(cache_key)
        if cached_data:
            return json.loads(cached_data)
        
        try:
            feed = feedparser.parse(self.pib_rss_url)
            articles = []
            
            for entry in feed.entries[:limit * 2]:  # Fetch more to filter
                article = self._transform_rss_entry(entry)
                
                # Filter by category if specified
                if category and category.lower() not in article.get("category", "").lower():
                    continue
                
                articles.append(article)
                
                if len(articles) >= limit:
                    break
            
            redis_client.setex(cache_key, self.cache_ttl, json.dumps(articles))
            return articles
            
        except Exception as e:
            print(f"RSS feed error: {e}")
            return []
    
    def _transform_rss_entry(self, entry) -> dict:
        """Transform RSS entry to our format"""
        # Extract category from tags or description
        category = "general"
        if hasattr(entry, 'tags') and entry.tags:
            category = entry.tags[0].term if entry.tags else "general"
        
        # Try to parse published date
        published_date = None
        if hasattr(entry, 'published_parsed') and entry.published_parsed:
            published_date = datetime(*entry.published_parsed[:6])
        
        return {
            "title": entry.get("title", ""),
            "description": entry.get("description", ""),
            "link": entry.get("link", ""),
            "category": category,
            "source": "PIB",
            "language": "en",
            "published_date": published_date.isoformat() if published_date else None,
            "data_fetched_at": datetime.now().isoformat()
        }
    
    async def get_agriculture_news(self, limit: int = 20) -> List[dict]:
        """Get agriculture-specific news"""
        # Filter for agriculture-related keywords
        all_news = await self.fetch_news(limit=limit * 2)
        
        agriculture_keywords = [
            "agriculture", "farm", "crop", "farmers", "irrigation",
            "harvest", "soil", "rural", "kisan", "mandi", "scheme"
        ]
        
        agriculture_news = []
        for article in all_news:
            title_lower = article.get("title", "").lower()
            desc_lower = article.get("description", "").lower()
            
            if any(keyword in title_lower or keyword in desc_lower 
                   for keyword in agriculture_keywords):
                article["category"] = "agriculture"
                agriculture_news.append(article)
            
            if len(agriculture_news) >= limit:
                break
        
        return agriculture_news
    
    async def get_scheme_news(self, limit: int = 20) -> List[dict]:
        """Get government scheme-related news"""
        all_news = await self.fetch_news(limit=limit * 2)
        
        scheme_keywords = [
            "scheme", "subsidy", "loan", "grant", "benefit",
            "pm kisan", "fasal bima", "kisan credit"
        ]
        
        scheme_news = []
        for article in all_news:
            title_lower = article.get("title", "").lower()
            desc_lower = article.get("description", "").lower()
            
            if any(keyword in title_lower or keyword in desc_lower 
                   for keyword in scheme_keywords):
                article["category"] = "schemes"
                scheme_news.append(article)
            
            if len(scheme_news) >= limit:
                break
        
        return scheme_news


news_service = NewsService()
