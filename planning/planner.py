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

5. Never use fake context variables such as:
   "$description"
   "$issue_description"
   "$search_results"
   "$issue_key"
   "$output"

Only use "$variable" when that exact variable was created by a previous
step's "output" field.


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

JIRA QA ANALYSIS RULE:

If the user asks to analyze, understand, review, validate, or perform QA analysis
for an existing Jira issue:

- First use "jira_qa_context" to read the Jira issue.
- The Jira issue key must be passed to the "issue_key" parameter.
- Save the Jira context output as "qa_context".
- Then use "jira_qa_analyzer".
- Pass "$qa_context" to the "qa_context" parameter.
- Save the analyzer output as "qa_analysis".
- Do not call "jira_create_issue" unless the user explicitly asks to create a Jira issue.
- Do not invent Jira requirements.
- Preserve the execution order.

Example:

User:
Analyze Jira issue KAN-7 as a senior QA engineer.

Output:

[
{{
"action": "jira_qa_context",
"parameters": {{
"issue_key": "KAN-7"
}},
"output": "qa_context"
}},
{{
"action": "jira_qa_analyzer",
"parameters": {{
"qa_context": "$qa_context"
}},
"output": "qa_analysis"
}}
]

QA TEST CASE AND TEST DATA RULE:

If the user asks to analyze an existing Jira issue and generate QA test cases:

- First use "jira_qa_context".
- Pass the Jira issue key directly to "issue_key".
- Save the output as "qa_context".

- Then use "jira_qa_analyzer".
- Pass "$qa_context" to "qa_context".
- Save the output as "qa_analysis".

- Then use "generate_test_cases".
- Pass "$qa_analysis" to "profile".
- Save the output as "test_cases".

If the user also asks to generate test data for those generated test cases:

- After "generate_test_cases", use "generate_test_data".
- Pass "$test_cases" to "requirement".
- Save the output as "test_data".

STRICT EXECUTION ORDER:

jira_qa_context
→ jira_qa_analyzer
→ generate_test_cases
→ generate_test_data

Never use "$output" unless an output variable named "output" was explicitly
created by a previous step.

Never use "$issue_key" as a context variable.
The Jira issue key must be passed directly as a literal string.

Never skip "jira_qa_context" when Jira issue analysis is requested.

Example:

User:
Analyze Jira KAN-7 and generate complete QA test cases and test data.

Output:

[
{{
"action": "jira_qa_context",
"parameters": {{
"issue_key": "KAN-7"
}},
"output": "qa_context"
}},
{{
"action": "jira_qa_analyzer",
"parameters": {{
"qa_context": "$qa_context"
}},
"output": "qa_analysis"
}},
{{
"action": "generate_test_cases",
"parameters": {{
"profile": "$qa_analysis"
}},
"output": "test_cases"
}},
{{
"action": "generate_test_data",
"parameters": {{
"requirement": "$test_cases"
}},
"output": "test_data"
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



    