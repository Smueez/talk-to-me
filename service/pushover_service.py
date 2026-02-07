import requests

from config import app_settings


class PushOverService:
    @staticmethod
    def push(message: str):
        print(f"Push: {message}")
        payload = {"user": app_settings.pushover_user, "token": app_settings.pushover_token, "message": message}
        requests.post(app_settings.pushover_url, data=payload)