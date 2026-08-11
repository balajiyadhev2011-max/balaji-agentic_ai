import json

from models.router_provider import get_router
from dotenv import load_dotenv
from utils.json_parser import parse_json_response

load_dotenv()

router = get_router()


def generate_test_data(requirement):

    if isinstance(requirement, (list, dict)):
        requirement = json.dumps(requirement, indent=2)

    prompt = f"""
You are a Senior QA Automation Engineer.

Generate realistic test data for the following test cases.

Test Cases:
{requirement}

Rules:
1. Generate data for every applicable test case.
2. Include valid data.
3. Include invalid data.
4. Include empty values where applicable.
5. Include boundary values where applicable.
6. Include special characters where applicable.
7. Include security-related values where applicable.
8. Do NOT invent application-specific rules that are not present.
9. If exact username/password rules are unknown, use clearly marked representative values.
10. Keep expected results consistent with the test case.

Return ONLY valid JSON.
Do NOT return markdown.
Do NOT return code fences.
Do NOT return explanations.

Use this exact structure:

[
  {{
    "test_name": "Valid Login",
    "data_type": "valid",
    "username": "tomsmith",
    "password": "SuperSecretPassword!",
    "expected": "Login should be successful"
  }}
]
"""

    response = router.generate(prompt)

    print("RAW TEST DATA RESPONSE:")
    print(response)

    result = parse_json_response(response)

    print(f"Generated {len(result)} test data records successfully.")

    return result