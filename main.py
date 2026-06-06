import asyncio
import logging
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from config import BOT_TOKEN
from database.db import init_db
from bot.commands import start, help_command, recent, search, delete
from bot.handlers import handle_message

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)


async def main():
    # Init DB
    await init_db()

    # Build app
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("recent", recent))
    app.add_handler(CommandHandler("search", search))
    app.add_handler(CommandHandler("delete", delete))

    # Message handler — catches everything else
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_message))

    print("🚀 VekVault is running...")
    await app.run_polling()


if __name__ == "__main__":
    import sys
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("recent", recent))
    app.add_handler(CommandHandler("search", search))
    app.add_handler(CommandHandler("delete", delete))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_message))

    print("🚀 VekVault is running...")
    app.run_polling()
