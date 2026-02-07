import os

from dotenv import load_dotenv
from pydantic.v1 import BaseSettings

load_dotenv()
class Settings(BaseSettings):
    pushover_user = os.getenv("PUSHOVER_USER")
    pushover_token = os.getenv("PUSHOVER_TOKEN")
    pushover_url = os.getenv("PUSHOVER_URL")
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    huggingface_key = os.getenv("HF_TOKEN")

app_settings = Settings()