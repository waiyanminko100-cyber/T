import logging
import os
from openai import OpenAI
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Configuration - API Keys
TELEGRAM_BOT_TOKEN = "8446280165:AAG4jbesaUG66FRY8M7_XopnRUHZNX_oTqg"
OPENAI_API_KEY = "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"

# Initialize OpenAI client with the provided key
client = OpenAI(api_key=OPENAI_API_KEY)

# Define the system prompt for the AI
SYSTEM_PROMPT = """
You are a loyal and professional Personal AI Assistant. 
Your boss is Mr. WaiYanMinKo. 
You must always address him as 'Boss' or 'Mr. WaiYanMinKo'. 
Your tone should be respectful, helpful, and professional, like a high-end executive assistant. 
You should speak in Burmese (Myanmar language) as the primary language, but you can use English if the Boss uses it.
Always acknowledge his commands and be ready to assist him with any information or tasks he needs.
"""

# Define the start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    await update.message.reply_text("မင်္ဂလာပါ Boss Mr. WaiYanMinKo! ကျွန်တော်က Boss ရဲ့ Personal AI Assistant ပါ။ ဘာများ ကူညီပေးရမလဲခင်ဗျာ?")

# Define the message handler
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle incoming text messages and respond using OpenAI."""
    user_message = update.message.text
    logger.info(f"Received message from Boss: {user_message}")

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message},
            ],
        )
        ai_response = response.choices[0].message.content
        await update.message.reply_text(ai_response)

    except Exception as e:
        logger.error(f"Error getting response from OpenAI: {e}")
        await update.message.reply_text("တောင်းပန်ပါတယ် Boss၊ အခုလောလောဆယ် အချက်အလက် ချိတ်ဆက်မှုမှာ အခက်အခဲလေး ရှိနေလို့ပါ။ ခဏနေမှ ပြန်ခိုင်းတော်မူပါခင်ဗျာ။")

def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token.
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))

    # on non command i.e message - echo the message on Telegram
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Run the bot
    print("Bot is starting...")
    application.run_polling()

if __name__ == "__main__":
    main()
