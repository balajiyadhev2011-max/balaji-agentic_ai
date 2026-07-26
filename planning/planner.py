import json
from google import genai
from dotenv import load_dotenv
import os
from my_tools.tool_router import TOOL_REGISTRY, get_tool_schema
from my_tools.interview_questions import interview_questions

tool_schema=get_tool_schema()

class Planner:
    def __init__(self):

        load_dotenv()
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = "gemini-flash-latest"
        



    def create_plan(self, user_input):
        prompt = f"""
You are an AI Planner.

Available tools:
{json.dumps(get_tool_schema(), indent=2)}


Rules:
- Use ONLY the available actions.
- Return ONLY valid JSON.
- When a tool produces data that another tool needs, save it using the "output" field.
- If another tool needs that data, reference it in the parameters using "$output_name".
- Never leave required parameters empty if they depend on a previous tool's output.
- Use the exact parameter names expected by the tool.
- Do not invent parameter names.
- Each tool description includes the exact parameter names.
- If the user asks for multiple tasks, create one action for each task in the correct order.



Format:
[
 {{
  "action": "tool_name",
  "parameters": {{}},
  "output": "variable_name"

 }}
]

Example:
[
  {{
    "action": "get_profile",
    "parameters": {{
      "name": "bala"
    }},
    "output": "bala_profile"
  }},
  {{
    "action": "create_resume",
    "parameters": {{
      "profile": "$bala_profile"
    }},
    "output": "bala_resume"
  }}
]

User Request:   
{user_input}
"""
        response = self.client.models.generate_content(
        model= self.model, contents=prompt
     )
        print("RAW GEMINI RESPONSE:")
        print(response.text)

        text = response.text.strip()

        text = text.replace("```json", "")
        text = text.replace("```", "")


        return json.loads(text)

if __name__ == "__main__":

    planner = Planner()

    task = input("Task: ")

    plan = planner.create_plan(task)

    print(plan)    



    