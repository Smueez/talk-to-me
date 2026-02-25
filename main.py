# from google import genai
#
# from config import app_settings
import gradio as gr
from service.llm_service.llm_service import LLMService

# google_client = genai.Client(api_key=app_settings.GOOGLE_API_KEY)
if __name__ == "__main__":
    llm_service = LLMService()
    gr.ChatInterface(llm_service.chat).launch()

