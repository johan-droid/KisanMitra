from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "KisanMitra"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "your-secret-key-change-in-production"
    
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/kisanmitra"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # API Keys
    IMD_API_KEY: Optional[str] = None
    DATA_GOV_IN_API_KEY: Optional[str] = None
    TELEGRAM_BOT_TOKEN: Optional[str] = None
    OPENWEATHER_API_KEY: Optional[str] = None
    GOOGLE_SPEECH_TO_TEXT_API_KEY: Optional[str] = None
    
    # Twilio (for SMS)
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_AUTH_TOKEN: Optional[str] = None
    TWILIO_PHONE_NUMBER: Optional[str] = None
    
    # CORS
    FRONTEND_URL: str = "http://localhost:3000"
    
    # External APIs
    IMD_BASE_URL: str = "https://mausam.imd.gov.in/api"
    AGMARKNET_BASE_URL: str = "https://agmarknet.gov.in"
    PIB_RSS_URL: str = "https://www.pib.gov.in/ViewRss.aspx?reg=3&lang=2"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
