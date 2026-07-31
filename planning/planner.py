import json
from models.llm_router import LLMRouter
from dotenv import load_dotenv
import os
from my_tools.tool_router import TOOL_REGISTRY, get_tool_schema
from my_tools.interview_questions import interview_questions

tool_schema=get_tool_schema()

class Planner:
    def __init__(self, router):
        

        load_dotenv()
        self.router = router
        print("Planner Router:", id(self.router))
        



    def create_plan(self, user_input, intent):
      prompt = f"""
    You are an AI Planner.

    User intent:
    {intent}

    User Request:
    {user_input}   

    Available tools:
    {json.dumps(get_tool_schema(), indent=2)}


    Rules:
    - Use ONLY the available actions.
    - Return ONLY valid JSON.
    - When a tool produces data that another tool needs, save it using the "output" field.
    - If another tool needs that data, reference it in the parameters using "$output_name".
    - Only use "$output_name" when the value comes from a previous tool.
    - Otherwise, pass the user's original text directly.
    - Never leave required parameters empty if they depend on a previous tool's output.
    - Use the exact parameter names expected by the tool.
    - Do not invent parameter names.
    - Each tool description includes the exact parameter names.
    - If the user asks for multiple tasks, create one action for each task in the correct order.
    -Choose tools only when required.
    -For identity questions use rag_search or get_profile.
    -Do not use unrelated tools.
    -If one tool output is needed by another tool,
    -use the output variable with $ prefix.
    Do not add explanations.
    Do not add comments.
    Do not use //.
    Do not use markdown.

    Bug report rules:

    - Do NOT use rag_search before bug_report_generator.
    - The bug_report_generator should use the user's issue description directly.
    - If the user has not provided an issue description, return an empty plan.

    Example:

    User:
    Create a bug report for login page user cannot login.

    Plan:

    [
      {{
        "action":"bug_report_generator",
        "parameters":{{
          "description":"Login page user cannot login."
        }},
        "output":"bug_report"
      }}
    ]

    Important:
    Always provide all required parameters.
    For get_profile tool, name parameter is mandatory.
    Never create empty parameters.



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
      print("AVAILABLE TOOLS:")
      print(json.dumps(get_tool_schema(), indent=2))
      response = self.router.generate(prompt)

            
      print("RAW GEMINI RESPONSE:")
      print(response)

      text = response.strip()



      text = text.replace("```json", "")
      text = text.replace("```", "")
      text= text.strip()

      start = text.find("[")
      end = text.find("]")+1

      clean_json = text[start:end]

      lines = clean_json.splitlines()

      clean_json = "\n".join(
      line.split("//")[0].rstrip()
      for line in lines
      )


      return json.loads(clean_json)

if __name__ == "__main__":
     
    from models.llm_router import LLMRouter

    router = LLMRouter()

    planner = Planner(router)

    task = input("Task: ")

    plan = planner.create_plan(task)

    print(plan)    



    