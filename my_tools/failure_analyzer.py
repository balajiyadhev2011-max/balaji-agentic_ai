import json
import re

from models.router_provider import get_router
from dotenv import load_dotenv


load_dotenv()

router = get_router()


ALLOWED_CATEGORIES = [
    "Application defect",
    "Locator issue",
    "Test data issue",
    "Environment issue",
    "Timing / synchronization issue",
    "Configuration issue",
    "Automation framework issue",
    "API issue",
]


def analyze_failure(failure_details):

    prompt = f"""
You are a Senior QA Automation Engineer with strong
Selenium, Java, TestNG and debugging experience.

Analyze the following automated test failure.

=========================================================
FAILURE DETAILS
=========================================================

{failure_details}


=========================================================
CLASSIFICATION RULES
=========================================================

Determine the MOST LIKELY root cause.

Use ONLY one of these categories:

1. Application defect
2. Locator issue
3. Test data issue
4. Environment issue
5. Timing / synchronization issue
6. Configuration issue
7. Automation framework issue
8. API issue


=========================================================
IMPORTANT CLASSIFICATION GUIDELINES
=========================================================

Application defect:
Use when the application behavior itself is incorrect.

Examples:
- Expected page is not displayed
- Login fails with valid credentials
- Button does not perform expected action
- Application returns incorrect result
- Functional requirement is broken

Locator issue:
Use when Selenium cannot find or interact with an element
because the locator is wrong, outdated or incorrect.

Examples:
- NoSuchElementException
- Element not found
- Invalid selector
- Wrong CSS selector
- Wrong XPath

Test data issue:
Use when the test input/data is invalid or incorrect.

Environment issue:
Use for browser, OS, server, network or external environment
problems.

Timing / synchronization issue:
Use for waits, race conditions or elements not ready.

Configuration issue:
Use for Maven, TestNG, properties, environment variables,
project configuration or build configuration.

Automation framework issue:
Use when the failure is caused by the test framework/code
rather than the application.

API issue:
Use when an API/service/backend API call is the primary cause.

=========================================================
IMPORTANT
=========================================================

Do NOT classify a failure as Application defect merely because
a test failed.

Use the actual failure evidence.

For Selenium/TestNG failures:

- Timeout locating an element -> usually Locator issue or
  Timing / synchronization issue.
- NoSuchElementException -> usually Locator issue.
- Invalid selector -> Locator issue.
- WebDriver/browser startup failure -> Environment issue.
- Maven compilation failure -> Configuration issue or
  Automation framework issue.
- Test data mismatch -> Test data issue.
- Assertion failure -> DO NOT automatically classify as
  Application defect.

For assertion failures, inspect the assertion message carefully.

If the assertion message contains evidence that the test itself
was intentionally designed to fail, for example:
"Intentional failure for QA pipeline testing",
"forced failure",
"deliberate failure",
"test pipeline failure",
or similar wording:

-> classify as "Automation framework issue"

because the failure was intentionally introduced by the test.

If the assertion clearly proves that the application returned
an incorrect result compared with a valid expected behavior:

-> classify as "Application defect".

Always use the actual failure message, stack trace,
test method name, and line number as evidence.
Do not invent application behavior.


=========================================================
OUTPUT FORMAT
=========================================================

Return ONLY valid JSON.

Do NOT include markdown.

Do NOT include ```json.

Do NOT include explanations outside JSON.

Use EXACTLY these fields:

{{
    "failure_summary": "Short summary of the failure",
    "root_cause": "Probable root cause",
    "category": "One allowed category",
    "suggested_fix": "Suggested fix",
    "next_action": "Recommended next testing action"
}}

The category MUST be exactly one of:

{json.dumps(ALLOWED_CATEGORIES)}
"""

    try:

        response = router.generate(
            prompt
        ).strip()

        print("RAW FAILURE ANALYSIS:")
        print(response)

        # -----------------------------------------------------
        # Remove markdown fences
        # -----------------------------------------------------

        response = re.sub(
            r"^```(?:json)?\s*",
            "",
            response,
            flags=re.IGNORECASE
        )

        response = re.sub(
            r"\s*```$",
            "",
            response,
            flags=re.IGNORECASE
        ).strip()

        # -----------------------------------------------------
        # Extract JSON object if model added extra text
        # -----------------------------------------------------

        json_match = re.search(
            r"\{.*\}",
            response,
            flags=re.DOTALL
        )

        if json_match:

            response = json_match.group(0)

        # -----------------------------------------------------
        # Parse JSON
        # -----------------------------------------------------

        result = json.loads(
            response
        )

        # -----------------------------------------------------
        # Validate required fields
        # -----------------------------------------------------

        required_fields = [
            "failure_summary",
            "root_cause",
            "category",
            "suggested_fix",
            "next_action"
        ]

        for field in required_fields:

            if field not in result:

                raise ValueError(
                    f"Missing field: {field}"
                )

        # -----------------------------------------------------
        # Validate category
        # -----------------------------------------------------

        category = result["category"]

        if category not in ALLOWED_CATEGORIES:

            print(
                f"Invalid AI category: {category}"
            )

            result["category"] = (
                "Automation framework issue"
            )

        # -----------------------------------------------------
        # Normalize values
        # -----------------------------------------------------

        result["failure_summary"] = str(
            result["failure_summary"]
        )

        result["root_cause"] = str(
            result["root_cause"]
        )

        result["category"] = str(
            result["category"]
        )

        result["suggested_fix"] = str(
            result["suggested_fix"]
        )

        result["next_action"] = str(
            result["next_action"]
        )

        print("PARSED FAILURE ANALYSIS:")
        print(
            json.dumps(
                result,
                indent=2
            )
        )

        return result

    except Exception as e:

        print(
            "❌ Failure analysis failed:",
            e
        )

        return {
            "failure_summary":
                "Unable to analyze test failure",

            "root_cause":
                f"Failure analysis error: {str(e)}",

            "category":
                "Automation framework issue",

            "suggested_fix":
                "Review the Selenium/Maven failure output manually",

            "next_action":
                "Investigate the failed test manually"
        }