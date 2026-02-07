from google import genai

from config import app_settings

google_client = genai.Client(api_key=app_settings.GOOGLE_API_KEY)