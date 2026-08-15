from dotenv import load_dotenv
from my_tools.excel_generator import create_bug_excel
from models.router_provider import get_router

import json
import re


load_dotenv()

router = get_router()


REQUIRED_FIELDS = [
    "id",
    "module",
    "title",
    "description",
    "steps",
    "expected",
    "actual",
    "severity",
    "priority"
]


def clean_json_response(response):
    """
    Remove markdown fences and extract JSON object.
    """

    if not response:
        return ""

    response = response.strip()

    # Remove ```json / ``` fences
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
    )

    response = response.strip()

    # If model added extra text around JSON,
    # extract the first JSON object.
    start = response.find("{")
    end = response.rfind("}")

    if start != -1 and end != -1 and end > start:
        response = response[start:end + 1]

    return response.strip()

def validate_bug_data(bug_data):
    """
    Validate generated bug report.
    """

    errors = []

    if not isinstance(bug_data, dict):

        return False, [
            "Bug report is not a JSON object."
        ]

    # ---------------------------------------------------------
    # Required fields
    # ---------------------------------------------------------

    for field in REQUIRED_FIELDS:

        if field not in bug_data:

            errors.append(
                f"Missing field: {field}"
            )

            continue

        value = bug_data[field]

        if value is None:

            errors.append(
                f"Empty field: {field}"
            )

            continue

        if not str(value).strip():

            errors.append(
                f"Empty field: {field}"
            )

    # ---------------------------------------------------------
    # Validate severity
    # ---------------------------------------------------------

    allowed_severity = {
        "Low",
        "Medium",
        "High",
        "Critical"
    }

    if "severity" in bug_data:

        severity = str(
            bug_data["severity"]
        ).strip()

        if severity not in allowed_severity:

            errors.append(
                f"Invalid severity: {severity}"
            )

    # ---------------------------------------------------------
    # Validate priority
    # ---------------------------------------------------------

    allowed_priority = {
        "Low",
        "Medium",
        "High",
        "Critical"
    }

    if "priority" in bug_data:

        priority = str(
            bug_data["priority"]
        ).strip()

        if priority not in allowed_priority:

            errors.append(
                f"Invalid priority: {priority}"
            )

    # ---------------------------------------------------------
    # Validate description
    # ---------------------------------------------------------

    if (
        "description" in bug_data
        and not str(
            bug_data["description"]
        ).strip()
    ):

        errors.append(
            "Description cannot be empty."
        )

    # ---------------------------------------------------------
    # Validate actual
    # ---------------------------------------------------------

    if (
        "actual" in bug_data
        and not str(
            bug_data["actual"]
        ).strip()
    ):

        errors.append(
            "Actual result cannot be empty."
        )

    # ---------------------------------------------------------
    # Validate expected
    # ---------------------------------------------------------

    if (
        "expected" in bug_data
        and not str(
            bug_data["expected"]
        ).strip()
    ):

        errors.append(
            "Expected result cannot be empty."
        )

    # ---------------------------------------------------------
    # Validate steps
    # ---------------------------------------------------------

    if "steps" in bug_data:

        steps = str(
            bug_data["steps"]
        ).strip()

        if len(steps) < 10:

            errors.append(
                "Steps are too short."
            )

    # ---------------------------------------------------------
    # Final result
    # ---------------------------------------------------------

    if errors:

        return False, errors

    return True, []


def generate_bug_json(issue, repair=False, missing_fields=None):

    if not repair:

        prompt = f"""
You are a Senior QA Engineer.

Create a professional and complete bug report from the following
failure analysis.

Failure Analysis:
{issue}

STRICT RULES:

1. Return ONLY one valid JSON object.
2. Do not use markdown.
3. Do not use ```json.
4. Do not add explanations.
5. Do not add comments.
6. Use exactly these fields:
   id
   module
   title
   description
   steps
   expected
   actual
   severity
   priority

7. NEVER return an empty value.
8. Every field must contain meaningful text.
9. The description field is mandatory.
10. The description must clearly explain the reported failure.
11. The actual field must explain what actually failed.
12. The expected field must explain the expected behavior.
13. The steps field must contain reproducible steps.
14. If exact steps are unavailable, derive reasonable steps ONLY
    from the provided failure analysis.
15. Do not invent unrelated application behavior.
16. Severity must be meaningful.
17. Priority must be meaningful.
18. Preserve important technical information from the failure analysis.
19. The bug report must describe the actual reported failure,
    not a generic example.

Return exactly this structure:

{{
    "id": "BUG-001",
    "module": "Relevant module",
    "title": "Clear bug title",
    "description": "Clear explanation of the failure",
    "steps": "1. Step one\\n2. Step two\\n3. Step three",
    "expected": "Expected application behavior",
    "actual": "Actual observed behavior",
    "severity": "High",
    "priority": "High"
}}

Failure Analysis:
{issue}
"""

    else:

        prompt = f"""
You are a Senior QA Engineer repairing an incomplete bug report.

Original Failure Analysis:
{issue}

The previous generated bug report contained empty or missing fields:

{missing_fields}

Create a COMPLETE corrected bug report.

STRICT RULES:

1. Return ONLY one valid JSON object.
2. Do not use markdown.
3. Do not use ```json.
4. Do not add explanations.
5. Do not add comments.
6. Use exactly these fields:
   id
   module
   title
   description
   steps
   expected
   actual
   severity
   priority

7. NEVER return empty strings.
8. NEVER return null.
9. Every field must contain meaningful text.
10. The description MUST explain the reported failure.
11. The actual MUST describe the observed failure.
12. The expected MUST describe the expected behavior.
13. The steps MUST contain reproducible steps.
14. Use only information available in the failure analysis.
15. Do not invent unrelated application details.

Return exactly:

{{
    "id": "BUG-001",
    "module": "Relevant module",
    "title": "Clear bug title",
    "description": "Clear explanation of the failure",
    "steps": "1. Step one\\n2. Step two\\n3. Step three",
    "expected": "Expected behavior",
    "actual": "Actual behavior",
    "severity": "High",
    "priority": "High"
}}

Failure Analysis:
{issue}
"""

    response = router.generate(prompt)

    return clean_json_response(response)


def bug_report_generator(description):

    # -----------------------------------------
    # Convert input into readable text
    # -----------------------------------------

    if isinstance(description, (dict, list)):

        issue = json.dumps(
            description,
            indent=2,
            ensure_ascii=False
        )

    else:

        issue = str(description)

    # -----------------------------------------
    # First generation
    # -----------------------------------------

    print("\nGenerating bug report...")

    response = generate_bug_json(issue)

    print("\nBUG JSON:")
    print(response)

    # -----------------------------------------
    # Parse JSON
    # -----------------------------------------

    try:

        bug_data = json.loads(response)

    except json.JSONDecodeError:

        print(
            "\nBug JSON is invalid. "
            "Attempting repair..."
        )

        bug_data = None

    # -----------------------------------------
    # Validate first generation
    # -----------------------------------------

    if bug_data is not None:

        is_valid, missing_fields = validate_bug_data(
            bug_data
        )

    else:

        is_valid = False
        missing_fields = [
            "invalid_json"
        ]

    # -----------------------------------------
    # Repair attempt
    # -----------------------------------------

    if not is_valid:

        print(
            "\nBug report validation FAILED."
        )

        print(
            "Missing/invalid fields:",
            missing_fields
        )

        print(
            "\nAttempting bug report repair..."
        )

        repaired_response = generate_bug_json(
            issue,
            repair=True,
            missing_fields=missing_fields
        )

        print("\nREPAIRED BUG JSON:")
        print(repaired_response)

        try:

            repaired_data = json.loads(
                repaired_response
            )

        except json.JSONDecodeError:

            return {
                "success": False,
                "message": (
                    "Bug report generation failed: "
                    "repair response was not valid JSON."
                ),
                "file": None,
                "bug_data": None
            }

        # Validate repaired result

        is_valid, missing_fields = validate_bug_data(
            repaired_data
        )

        if not is_valid:

            return {
                "success": False,
                "message": (
                    "Bug report still contains "
                    "invalid or empty required fields: "
                    + ", ".join(missing_fields)
                ),
                "file": None,
                "bug_data": repaired_data
            }

        bug_data = repaired_data

    # -----------------------------------------
    # Final validation
    # -----------------------------------------

    is_valid, missing_fields = validate_bug_data(
        bug_data
    )

    if not is_valid:

        return {
            "success": False,
            "message": (
                "Bug report validation failed: "
                + ", ".join(missing_fields)
            ),
            "file": None,
            "bug_data": bug_data
        }

    # -----------------------------------------
    # Create Excel
    # -----------------------------------------

    try:

        file = create_bug_excel(
            bug_data
        )

    except Exception as e:

        return {
            "success": False,
            "message": (
                f"Failed to create bug Excel: {str(e)}"
            ),
            "file": None,
            "bug_data": bug_data
        }

    # -----------------------------------------
    # Success
    # -----------------------------------------

    print(
        "\nBug report created successfully."
    )

    print(
        "Excel:",
        file
    )

    return {
        "success": True,
        "message": "Bug report created successfully.",
        "file": file,
        "bug_data": bug_data
    }