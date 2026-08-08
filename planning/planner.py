import json
from models.router_provider import get_router
from dotenv import load_dotenv
import os
from my_tools.tool_router import get_tool_schema


tool_schema=get_tool_schema()

class Planner:
    def __init__(self, router):
        

        load_dotenv()
        self.router = router
        print("Planner Router:", id(self.router))
        



    def create_plan(self, user_input, intent):

      prompt = f"""
You are an AI Planner.

Your job:
Convert the user request into a JSON execution plan using available tools.

User Intent:
{intent}

User Request:
{user_input}

Available Tools:
{json.dumps(get_tool_schema(), indent=2)}


STRICT RULES:

1. Return ONLY a valid JSON array.
2. Do not add explanations.
3. Do not add markdown.
4. Do not add comments.
5. Use ONLY available tools.
6. Use exact action names and parameter names from tool schema.
7. Do not invent parameters.
8. Choose tools only when required.


CONTEXT RULES:

1. If a tool output is required by another tool:
   - First tool must have an "output" field.
   - Next tool can use "$output_name".

2. Use "$variable" only when that variable was created by a previous step output.

3. Never create fake context variables.

4. If the required information is already available from the user request,
   pass the original user text directly.

5. Never use:
   "$description"
   "$issue_description"
   "$search_results"
   "$profile"

   unless the exact variable was created by a previous step.


GREETING RULE:

If user input is only greeting or casual conversation:

Examples:
hi
hello
hey
good morning

Return:

[]

JIRA RULE:

For Jira issue creation:

- Use the "jira_create_issue" tool.
- For project KAN, use issue_type "Story" by default.
- Valid KAN issue types are:
  - Epic
  - Story
  - Subtask
- Always provide:
  - project_key
  - summary
  - description
  - issue_type
- Use project_key "KAN" when the user asks to create an issue in the Agentic AI Jira project.
- Do not use "Task" for project KAN.
- Do not call any other tool unless required by the user's request.

Example:

User:
Create a Jira story for login validation failure.

Output:

[
{{
"action": "jira_create_issue",
"parameters": {{
"project_key": "KAN",
"summary": "Login validation failure",
"description": "Login validation failure",
"issue_type": "Story"
}},
"output": "jira_issue"
}}
]

BUG REPORT RULE:

For bug_report_generator:

- Use user's original issue description directly.
- Do not call rag_search.
- Do not call get_profile.
- Do not use context variables.

Example:

User:
Create bug report for login button not working after valid credentials.

Output:

[
    {{
        "action": "bug_report_generator",
        "parameters": {{
            "description": "login button not working after valid credentials"
        }},
        "output": "bug_report"
    }}
]


RESUME RULE:

For resume creation:

Step 1:
Call get_profile.

Step 2:
Save output as "user_profile".

Step 3:
Pass "$user_profile" to create_resume.


Example:

[
    {{
        "action": "get_profile",
        "parameters": {{}},
        "output": "user_profile"
    }},
    {{
        "action": "create_resume",
        "parameters": {{
            "profile": "$user_profile"
        }},
        "output": "resume"
    }}
]


MULTIPLE TASKS:

If user requests multiple tasks:

- Create one action for each task.
- Maintain correct execution order.
- Use previous outputs only when required.


OUTPUT FORMAT:

[
    {{
        "action": "tool_name",
        "parameters": {{}},
        "output": "variable_name"
    }}
]


User Request:
{user_input}

"""
      
      
      response = self.router.generate(prompt)
      print(response)

      text = response.strip()

      text = text.replace("```json", "")
      text = text.replace("```", "")
      text = text.strip()
      plan = json.loads(text)
      return plan

if __name__ == "__main__":
     
    from models.llm_router import LLMRouter

    router = get_router()

    planner = Planner(router)

    task = input("Task: ")

    plan = planner.create_plan(task)

    print(plan)    



    