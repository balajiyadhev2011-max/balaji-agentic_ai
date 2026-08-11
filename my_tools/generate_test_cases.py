from models.router_provider import get_router
from dotenv import load_dotenv
from utils.json_parser import parse_json_response

load_dotenv()

router = get_router()


def generate_test_cases(profile):

    prompt = f"""
You are a Senior QA Automation Engineer.

Generate comprehensive software test cases based on the following QA analysis.

QA Analysis:
{profile}

Create test cases covering:

1. Functional scenarios
2. Positive scenarios
3. Negative scenarios
4. Boundary and edge cases
5. Validation scenarios
6. API scenarios if applicable
7. UI scenarios if applicable
8. Security-related scenarios if applicable

Do not invent application-specific requirements that are not present
in the QA analysis. Clearly derive test cases from the provided context.

Return ONLY valid JSON.

Do NOT return:
- Markdown
- Code fences
- Explanations
- Comments
- Any text before or after JSON

Return an array in this format:

[
  {{
    "test_name": "Valid Login",
    "test_steps": [
      "Open login page",
      "Enter valid username",
      "Enter valid password",
      "Click Login"
    ],
    "test_data": "Username: <valid username>, Password: <valid password>",
    "expected_result": "Login should be successful"
  }}
]
"""

    response = router.generate(prompt)

    print("RAW TEST CASE RESPONSE:")
    print(response)

    result = parse_json_response(response)

    print(f"Generated {len(result)} test cases successfully.")

    return result