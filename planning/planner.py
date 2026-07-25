import json
from google import genai
from dotenv import load_dotenv
import os
from my_tools.tool_router import Available_Tools_Names


class Planner:
    def __init__(self):

        load_dotenv()
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = "gemini-flash-latest"
        



    def create_plan(self, user_input):
        prompt = f"""
You are an AI Planner.
If one tool depends on the output of a previous tool,
leave its parameters empty.

Available actions:
{Available_Tools_Names}

Rules:
- Use ONLY the available actions.
- Return ONLY valid JSON.
-If a tool requires the output of a previous tool,
-leave its parameters empty.
-The Executor will provide the required data.

Format:
[
 {{
  "action": "tool_name",
  "parameters": {{}}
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



    