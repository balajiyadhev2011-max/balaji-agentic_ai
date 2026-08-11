from models.router_provider import get_router
from dotenv import load_dotenv

load_dotenv()

router = get_router()


def generate_test_report(test_results):

    prompt = f"""
Generate a professional QA test execution report from the following test results.

Test Results:
{test_results}

Include:

1. Executive Summary
2. Total Tests
3. Passed Tests
4. Failed Tests
5. Skipped Tests
6. Failure Summary
7. Root Cause Summary
8. Risk Assessment
9. Recommendations
10. Final QA Status

Rules:
- Calculate or infer the totals from the provided results.
- Clearly distinguish passed, failed and skipped tests.
- Highlight critical failures.
- Provide actionable recommendations.
- Return a professional structured QA report.
"""

    response = router.generate(prompt)

    return response.strip()