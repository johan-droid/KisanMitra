# 🌾 KisanMitra

**Smart Agricultural Advisory System for Indian Farmers**

KisanMitra (किसान मित्र) is a dual-platform (Web + Telegram) agricultural advisory system that leverages India government APIs to provide real-time intelligence to farmers and rural communities with offline capabilities.

## 🎯 Features

### Weather Intelligence
- 🌤️ Real-time weather alerts and warnings
- 📅 7-day weather forecasts
- 🌡️ Temperature, humidity, and rainfall tracking
- ⚡ Severe weather notifications

### Market Intelligence
- 💰 Live crop prices from 3000+ mandis
- 📊 Price trends and historical data
- 🏪 Market comparison across locations
- 📈 Price predictions and alerts

### Government News & Schemes
- 📰 Latest agriculture news from PIB
- 🏛️ Government scheme updates
- 📋 Application deadline reminders
- ✅ Eligibility checker for schemes

### Telegram Bot
- 🤖 Interactive bot for farmers
- 🗣️ Voice message support
- 📷 Crop disease detection via photos
- 📅 Daily digest subscriptions

### ML/AI Features
- 🔬 Crop disease detection (image analysis)
- 📊 Yield prediction based on weather and soil
- 💹 Market price forecasting
- 🌱 Crop recommendations by season and location

## 🏗️ Architecture

### Backend (FastAPI + Python)
```
backend/
├── app/
│   ├── api/           # API routes (weather, market, news, ml, users)
│   ├── core/          # Configuration and database
│   ├── models/        # Database models
│   ├── schemas/       # Pydantic models
│   └── services/      # Business logic and API integrations
├── main.py            # FastAPI application
├── telegram_bot.py    # Telegram bot implementation
├── requirements.txt   # Python dependencies
└── init_db.py         # Database initialization
```

### Frontend (Next.js + React + TypeScript)
```
frontend/
├── src/
│   ├── app/           # Next.js app router
│   │   ├── api/       # API configuration
│   │   ├── page.tsx   # Home page
│   │   ├── weather/   # Weather page
│   │   ├── market/    # Market prices page
│   │   └── news/      # News page
│   ├── lib/           # Utility functions
│   └── hooks/         # React hooks
├── public/            # Static assets
│   ├── sw.js          # Service worker
│   └── manifest.json  # PWA manifest
└── package.json       # Node dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- PostgreSQL
- Redis

### Backend Setup

1. **Install dependencies:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Configure environment:**
```bash
cp .env.example .env
# Edit .env with your API keys and configuration
```

3. **Initialize database:**
```bash
python init_db.py
```

4. **Run the server:**
```bash
python main.py
```

### Frontend Setup

1. **Install dependencies:**
```bash
cd frontend
npm install
```

2. **Configure environment:**
Create `frontend/.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

3. **Run the development server:**
```bash
npm run dev
```

### Telegram Bot Setup

1. **Create a bot with BotFather:**
   - Open Telegram and search for @BotFather
   - Send `/newbot` and follow instructions
   - Copy the bot token

2. **Configure the token:**
Add to your `.env` file:
```
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
```

3. **Run the bot:**
```bash
python telegram_bot.py
```

## 🔌 API Integrations

### IMD Weather API
- Registration: https://mausam.imd.gov.in/responsive/apis.php
- Endpoints: Weather forecasts, warnings, historical data

### AGMARKNET (via data.gov.in)
- Registration: https://www.data.gov.in/apis
- API: Crop prices from 3000+ mandis

### PIB RSS Feeds
- No registration required
- URL: https://www.pib.gov.in/ViewRss.aspx

### OpenWeatherMap (Fallback)
- Registration: https://openweathermap.org/api
- Free tier: 1000 calls/day

## 📱 Progressive Web App (PWA)

KisanMitra works offline with:
- Service worker for caching
- IndexedDB for data storage
- Background sync for API requests
- App manifest for installability

## 🔒 Environment Variables

### Backend (.env)
```
# API Keys
IMD_API_KEY=your_imd_api_key_here
DATA_GOV_IN_API_KEY=your_data_gov_api_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
OPENWEATHER_API_KEY=your_openweather_api_key_here

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/kisanmitra
REDIS_URL=redis://localhost:6379/0

# Application
SECRET_KEY=your-secret-key-here
FRONTEND_URL=http://localhost:3000
DEBUG=True
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 📊 API Endpoints

### Weather
- `GET /api/weather/current/{station_id}` - Current weather
- `GET /api/weather/forecast/{station_id}?days=7` - Forecast
- `GET /api/weather/alerts/{state}` - Weather alerts

### Market
- `GET /api/market/prices?state=&commodity=&limit=50` - Market prices
- `GET /api/market/trends/{commodity}?days=30` - Price trends
- `GET /api/market/compare/{commodity}` - Price comparison

### News
- `GET /api/news/?category=&limit=20` - All news
- `GET /api/news/agriculture?limit=20` - Agriculture news
- `GET /api/news/schemes?limit=20` - Scheme updates

### ML/AI
- `POST /api/ml/analyze-image` - Crop disease detection
- `GET /api/ml/yield-prediction?crop_type=&state=` - Yield prediction
- `GET /api/ml/price-prediction?commodity=&state=` - Price prediction

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🚢 Deployment

### Backend
```bash
# Using Docker
docker build -t kisanmitra-backend .
docker run -p 8000:8000 kisanmitra-backend
```

### Frontend
```bash
# Build for production
cd frontend
npm run build

# Deploy to Vercel
vercel --prod
```

## 📈 Future Enhancements

- [ ] IoT sensor integration for soil monitoring
- [ ] Voice commands in regional languages
- [ ] SMS alerts for critical weather warnings
- [ ] Blockchain-based supply chain tracking
- [ ] Native mobile apps (Android/iOS)
- [ ] Integration with government payment systems

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- India Meteorological Department (IMD) for weather data
- Government of India for AGMARKNET data
- Press Information Bureau (PIB) for news feeds

## 📞 Support

For support, email support@kisanmitra.in or join our Telegram channel @KisanMitraSupport

---

**Made with ❤️ for Indian Farmers**
