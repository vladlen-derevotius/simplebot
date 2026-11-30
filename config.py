import os
from dotenv import load_dotenv


load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
DB_URL = os.getenv("DB_URL")


if not BOT_TOKEN:
    raise ValueError("Токен бота не найден! Проверьте файл .env")