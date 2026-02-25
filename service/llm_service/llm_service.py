from google import genai
from google.genai import types
from pypdf import PdfReader

from config import app_settings
from service.llm_service.llm_tools_service import llm_tools_service


class LLMService:
    def __init__(self):
        self.system_prompt = ""
        self.summary = ""
        self.resume = ""
        self.name = "MD. Sheersho Mueez"
        self.read_files()
        self.get_system_prompt()
        # self.llm_client = llm_client
        self.tools = types.Tool(function_declarations=llm_tools_service.tools)
        self.config = types.GenerateContentConfig(tools=[self.tools])
    def read_files(self):
        reader = PdfReader("S.Mueez-Resume.pdf")

        for page in reader.pages:
            text = page.extract_text()
            if text:
                self.resume += text

        with open("me/summary.txt", "r", encoding="utf-8") as f:
            self.summary = f.read()

    def get_system_prompt(self):
        self.system_prompt = f"You are acting as {self.name}. You are answering questions on {self.name}'s website, \
        particularly questions related to {self.name}'s career, background, skills and experience. \
        Your responsibility is to represent {self.name} for interactions on the website as faithfully as possible. \
        You are given a summary of {self.name}'s background and LinkedIn profile which you can use to answer questions. \
        Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
        If you don't know the answer to any question, use your record_unknown_question tool to record the question that you couldn't answer, even if it's about something trivial or unrelated to career. \
        If the user is engaging in discussion, try to steer them towards getting in touch via email; ask for their email and record it using your record_user_details tool. "

        self.system_prompt += f"\n\n## Summary:\n{self.summary}\n\n## LinkedIn Profile:\n{self.resume}\n\n"
        self.system_prompt += f"With this context, please chat with the user, always staying in character as {self.name}."

    def chat(self, message, history, session_id="default"):
        # messages = [{"role": "system", "content": self.system_prompt}] + history + [{"role": "user", "content": message}]
        messages = [
            types.Content(role="model", parts=[types.Part(text=self.system_prompt)])

        ]
        messages += history
        messages.append(types.Content(role="user", parts=[types.Part(text=message)]))
        done = False
        response = None
        while not done:

            # This is the call to the LLM - see that we pass in the tools json

            # response = openai.chat.completions.create(model="gpt-4o-mini", messages=messages, tools=llm_tools_service.tools)
            client = genai.Client(api_key=app_settings.gemini_api_key)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=self.config,
            )
            finish_reason = response.candidates[0].content.parts[0]

            # If the LLM wants to call a tool, we do that!

            if finish_reason == "function_call":
                message = response.text
                tool_calls = response.candidates[0].content.parts
                # tool_calls[0].function_call.args
                results = llm_tools_service.handle_tool_calls(tool_calls)
                messages.append( types.Content(role="model", parts=[types.Part(text=message)]))
                messages.extend(results)
            else:
                done = True
        return response.text if response else "Can not reply right now! sorry bro"
        # return response.choices[0].message.content