from models.router_provider import get_router
from dotenv import load_dotenv
from utils.json_parser import parse_json_response
from my_tools.excel_generator import create_test_cases_excel

load_dotenv()

router = get_router()


def generate_test_cases(profile):

    prompt = f"""
You are a Senior QA Engineer.

Generate QA test cases ONLY for the functionality explicitly described
in the requirement below.

REQUIREMENT:
{profile}

Generate EXACTLY 5 test cases.

IMPORTANT RULES:

1. Generate exactly 5 test cases.
2. Every test case MUST be related to the requirement.
3. Do NOT invent functionality that is not mentioned in the requirement.
4. Do NOT generate tests for features such as:
   - Forgot Password
   - Registration
   - Logout
   - Remember Me
   - Account Lock
   - Password Reset
   - CAPTCHA
   - Social Login
   unless they are explicitly mentioned in the requirement.
5. If the requirement is specifically about LOGIN, generate ONLY login-related
   scenarios.
6. For a login requirement, valid scenarios may include:
   - Valid username and valid password
   - Invalid username and valid password
   - Valid username and invalid password
   - Empty username and valid password
   - Valid username and empty password
   - Empty username and empty password
7. Do NOT create test cases for links or buttons that are not part of the
   requested functionality.
8. test_steps must contain only actions that belong to the requested feature.
9. test_data must contain realistic data required by the test.
10. expected_result must clearly describe the expected behaviour.
11. status must always be "Not Executed".

Each test case MUST contain exactly these fields:

- test_name
- module
- test_type
- priority
- test_steps
- test_data
- expected_result
- status

Return ONLY a valid JSON array.

Do NOT include markdown.
Do NOT include explanations.
Do NOT include ```json.
Do NOT generate more than 5 test cases.

Example for a LOGIN requirement:

[
  {{
    "test_name": "Valid Login",
    "module": "Login",
    "test_type": "Functional",
    "priority": "High",
    "test_steps": [
      "Open login page",
      "Enter valid username",
      "Enter valid password",
      "Click Login"
    ],
    "test_data": {{
      "username": "tomsmith",
      "password": "SuperSecretPassword!"
    }},
    "expected_result": "User should be successfully logged in and redirected to the secure area.",
    "status": "Not Executed"
  }},
  {{
    "test_name": "Invalid Username Login",
    "module": "Login",
    "test_type": "Negative",
    "priority": "High",
    "test_steps": [
      "Open login page",
      "Enter invalid username",
      "Enter valid password",
      "Click Login"
    ],
    "test_data": {{
      "username": "invaliduser",
      "password": "SuperSecretPassword!"
    }},
    "expected_result": "Login should fail and user should not be redirected to the secure area.",
    "status": "Not Executed"
  }}
]

Generate the remaining test cases using the same structure.

REQUIREMENT:
{profile}
"""

    response = router.generate(prompt)

    print("RAW TEST CASE RESPONSE:")
    print(response)

    result = parse_json_response(response)

    # Safety validation
    if not isinstance(result, list):
        raise ValueError(
            "Generated test cases must be a JSON array."
        )

    if len(result) != 5:
        raise ValueError(
            f"Expected exactly 5 test cases, but generated {len(result)}."
        )

    required_fields = {
        "test_name",
        "module",
        "test_type",
        "priority",
        "test_steps",
        "test_data",
        "expected_result",
        "status",
    }

    for index, test_case in enumerate(result, start=1):

        if not isinstance(test_case, dict):
            raise ValueError(
                f"Test case {index} is not a valid object."
            )

        missing_fields = required_fields - set(test_case.keys())

        if missing_fields:
            raise ValueError(
                f"Test case {index} is missing fields: "
                f"{sorted(missing_fields)}"
            )

        if not test_case["test_name"]:
            raise ValueError(
                f"Test case {index} has empty test_name."
            )

        if not test_case["test_steps"]:
            raise ValueError(
                f"Test case {index} has empty test_steps."
            )

        if not test_case["expected_result"]:
            raise ValueError(
                f"Test case {index} has empty expected_result."
            )

    print(
        f"Generated {len(result)} test cases successfully."
    )

    file = create_test_cases_excel(result)

    print(
        f"Test cases Excel created: {file}"
    )

    return result