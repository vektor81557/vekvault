import os
from pathlib import Path
from dotenv import load_dotenv

# Explicitly point to the .env file in the same folder as config.py
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN")
DATABASE_PATH = os.getenv("DATABASE_PATH", "vekvault.db")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is missing. Add it to your .env file.")