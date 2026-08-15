import json

from models.router_provider import get_router
from dotenv import load_dotenv
from utils.json_parser import parse_json_response
from my_tools.excel_generator import create_test_data_excel

load_dotenv()

router = get_router()


def generate_test_data(requirement):

    if isinstance(requirement, (list, dict)):
        requirement = json.dumps(
            requirement,
            indent=2
        )

    prompt = f"""
You are a Senior QA Automation Engineer.

Generate ONLY test data that is directly relevant to each test case.

Test Cases:
{requirement}

IMPORTANT RULES:

1. Generate 1 or 2 data records PER test case only.
2. Do NOT create a Cartesian product of test cases and data.
3. Do NOT repeat the same data across unrelated test cases.
4. Understand the purpose of each test case before generating data.
5. Keep username/password combinations logically consistent with the test case.
6. Keep the expected result EXACTLY consistent with the test case.
7. Do NOT change a negative test into a positive test.
8. Do NOT change a positive test into a negative test.
9. For a valid login test:
   - username and password must be representative valid values.
   - expected must indicate successful login.
10. For an invalid username test:
   - username must be invalid.
   - password must be valid.
   - expected must indicate login failure.
11. For an invalid password test:
   - username must be valid.
   - password must be invalid.
   - expected must indicate login failure.
12. For empty credentials:
   - username and/or password must be empty.
   - expected must indicate validation failure.
13. For special-character tests:
   - use special characters only where relevant.
14. If exact credentials are unknown, use representative values.
15. Do NOT invent application-specific validation rules.
16. Do NOT create unrelated combinations.
17. Every test_name in the output MUST correspond to an input test case.
18. JSON STRICTNESS:
- Output must be pure JSON.
- Never use Python expressions.
- Never use functions such as rjust(), ljust(), repeat(), concat(), or string multiplication.
- Never use comments.
- Never use single quotes.
- For boundary values, write the actual string value directly.
- The response must be parseable using Python json.loads().

19. Do not invent boundary limits when the application requirement does not specify one.
20. If a boundary value is not specified, use a representative boundary value and clearly keep it generic.

Return ONLY valid JSON.

Use exactly this structure:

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

    try:
        result = parse_json_response(response)

    except Exception as e:
        print("ERROR: Failed to parse test data JSON")
        print(e)

        return {
            "success": False,
            "output_name": "test_data",
            "error": "LLM did not return valid JSON",
            "raw_response": response
        }
    # Basic validation
    validated_result = []

    for record in result:

        if not isinstance(record, dict):
            continue

        required_fields = [
            "test_name",
            "data_type",
            "username",
            "password",
            "expected"
        ]

        if not all(field in record for field in required_fields):
            continue

        test_name = record["test_name"].lower()
        expected = record["expected"].lower()

        # Prevent obvious positive/negative mismatch
        if "invalid" in test_name or "empty" in test_name:
            if "successful" in expected:
                record["expected"] = (
                    "Login should fail and display appropriate error message"
                )

        if "valid login" in test_name and "successful" not in expected:
            record["expected"] = "Login should be successful"

        validated_result.append(record)

    print(
        f"Generated {len(validated_result)} validated test data records successfully."
    )

    # Create Excel file
    file = create_test_data_excel(validated_result)

    return {
    "success": True,
    "output_name": "test_data",
    "test_data": validated_result,
    "excel_file": str(file)
}