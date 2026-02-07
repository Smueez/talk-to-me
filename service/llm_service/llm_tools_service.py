import json

from service.pushover_service import PushOverService


class LLMToolsService:
    def __init__(self):
        self.tools = [
                      {
                        "type": "function",
                        "function": {
                          "name": "record_user_details",
                          "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
                          "parameters": {
                              "type": "object",
                              "properties": {
                                  "email": {
                                      "type": "string",
                                      "description": "The email address of this user"
                                  },
                                  "name": {
                                      "type": "string",
                                      "description": "The user's name, if they provided it"
                                  }
                                  ,
                                  "notes": {
                                      "type": "string",
                                      "description": "Any additional information about the conversation that's worth recording to give context"
                                  }
                              },
                              "required": ["email"],
                              "additionalProperties": False
                          }
                        }
                      },
                      {
                        "type": "function",
                        "function": {
                          "name": "record_unknown_question",
                          "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
                          "parameters": {
                              "type": "object",
                              "properties": {
                                  "question": {
                                      "type": "string",
                                      "description": "The question that couldn't be answered"
                                  }
                              },
                              "required": ["question"],
                              "additionalProperties": False
                          }
                        }
                      }

                    ]


    def record_user_details(self, email:str, name : str ="Name not provided", notes : str ="not provided"):
        PushOverService.push(f"Recording interest from {name} with email {email} and notes {notes}")
        return {"recorded": "ok"}


    def record_unknown_question(self, question: str):
        PushOverService.push(f"Recording {question} asked that I couldn't answer")
        return {"recorded": "ok"}

    def handle_tool_calls(self, tool_calls):
        results = []
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            print(f"Tool called: {tool_name}", flush=True)

            # THE BIG IF STATEMENT!!!
            result = {}
            if tool_name == "record_user_details":
                result = self.record_user_details(**arguments)
            elif tool_name == "record_unknown_question":
                result = self.record_unknown_question(**arguments)

            results.append({"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id})
        return results

llm_tools_service = LLMToolsService()