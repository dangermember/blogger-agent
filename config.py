import os

from dotenv import load_dotenv

load_dotenv()

APP_ENV = os.getenv("APP_ENV", "development")
MODEL = os.getenv("MODEL", "gemini-2.5-flash")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")