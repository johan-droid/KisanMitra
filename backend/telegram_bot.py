import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from app.services.weather_service import weather_service
from app.services.market_service import market_service
from app.services.news_service import news_service
from app.core.config import settings

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    welcome_message = f"""
🌾 Welcome to KisanMitra, {user.first_name}!

I'm your agricultural assistant. Here's what I can help you with:

/weather <location> - Get weather information
/market <commodity> - Get market prices
/news - Get latest agriculture news
/schemes - Get government scheme updates
/help - Show this help message

Example commands:
/weather Pune
/market Wheat
/news
    """
    await update.message.reply_text(welcome_message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a help message."""
    help_text = """
🌾 KisanMitra Commands:

/weather <location> - Get weather for a location
  Example: /weather Pune

/market <commodity> - Get market prices
  Example: /market Wheat

/news - Get latest agriculture news
/schemes - Get government scheme updates

/alerts - Subscribe to weather alerts
/status - Check your subscription status

/help - Show this help message
    """
    await update.message.reply_text(help_text)


async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Get weather information for a location."""
    if not context.args:
        await update.message.reply_text(
            "Please provide a location. Example: /weather Pune"
        )
        return
    
    location = ' '.join(context.args)
    await update.message.reply_text(f"Fetching weather for {location}...")
    
    try:
        weather_data = await weather_service.get_current_weather(location)
        
        if "error" in weather_data:
            await update.message.reply_text(
                f"Sorry, couldn't fetch weather data. Error: {weather_data['error']}"
            )
            return
        
        message = f"""
🌤️ Weather for {weather_data.get('station_name', location)}

🌡️ Temperature: {weather_data.get('temperature', 'N/A')}°C
💧 Humidity: {weather_data.get('humidity', 'N/A')}%
💨 Wind: {weather_data.get('wind_speed', 'N/A')} km/h
🌧️ Rainfall: {weather_data.get('rainfall', 0)} mm

Condition: {weather_data.get('weather_description', 'N/A')}
        """
        await update.message.reply_text(message)
    except Exception as e:
        logger.error(f"Error fetching weather: {e}")
        await update.message.reply_text("Sorry, there was an error fetching weather data.")


async def market_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Get market prices for a commodity."""
    if not context.args:
        await update.message.reply_text(
            "Please provide a commodity. Example: /market Wheat"
        )
        return
    
    commodity = ' '.join(context.args)
    await update.message.reply_text(f"Fetching market prices for {commodity}...")
    
    try:
        prices = await market_service.get_market_prices(commodity=commodity, limit=5)
        
        if not prices:
            await update.message.reply_text(
                f"Sorry, couldn't find market prices for {commodity}."
            )
            return
        
        message = f"💰 Market Prices for {commodity}:\n\n"
        for price in prices[:5]:
            message += f"""
📍 {price['market_name']}, {price['state']}
   Min: ₹{price['min_price']} | Max: ₹{price['max_price']}
   Modal: ₹{price['modal_price']}/Quintal
            """
        
        await update.message.reply_text(message)
    except Exception as e:
        logger.error(f"Error fetching market prices: {e}")
        await update.message.reply_text("Sorry, there was an error fetching market prices.")


async def news_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Get latest agriculture news."""
    await update.message.reply_text("Fetching latest agriculture news...")
    
    try:
        articles = await news_service.get_agriculture_news(limit=5)
        
        if not articles:
            await update.message.reply_text("No news articles available at the moment.")
            return
        
        message = "📰 Latest Agriculture News:\n\n"
        for article in articles[:5]:
            message += f"""
{article['title']}
{article['link']}
            """
        
        await update.message.reply_text(message)
    except Exception as e:
        logger.error(f"Error fetching news: {e}")
        await update.message.reply_text("Sorry, there was an error fetching news.")


async def schemes_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Get government scheme news."""
    await update.message.reply_text("Fetching government scheme updates...")
    
    try:
        articles = await news_service.get_scheme_news(limit=5)
        
        if not articles:
            await update.message.reply_text("No scheme updates available at the moment.")
            return
        
        message = "🏛️ Government Scheme Updates:\n\n"
        for article in articles[:5]:
            message += f"""
{article['title']}
{article['link']}
            """
        
        await update.message.reply_text(message)
    except Exception as e:
        logger.error(f"Error fetching schemes: {e}")
        await update.message.reply_text("Sorry, there was an error fetching scheme updates.")


async def alerts_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Subscribe to weather alerts."""
    user_id = update.effective_user.id
    # This would integrate with user database
    await update.message.reply_text(
        f"✅ Weather alerts subscription feature coming soon for user {user_id}!"
    )


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Check subscription status."""
    user_id = update.effective_user.id
    await update.message.reply_text(
        f"📊 Subscription status for user {user_id}:\n\n"
        f"Weather Alerts: Not subscribed\n"
        f"Market Alerts: Not subscribed\n"
        f"News Alerts: Not subscribed\n\n"
        f"Use /alerts to subscribe to notifications."
    )


def main() -> None:
    """Start the bot."""
    if not settings.TELEGRAM_BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN not set in environment variables")
        return
    
    # Create the Application
    application = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("weather", weather_command))
    application.add_handler(CommandHandler("market", market_command))
    application.add_handler(CommandHandler("news", news_command))
    application.add_handler(CommandHandler("schemes", schemes_command))
    application.add_handler(CommandHandler("alerts", alerts_command))
    application.add_handler(CommandHandler("status", status_command))

    # Run the bot
    logger.info("Starting KisanMitra Telegram Bot...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
