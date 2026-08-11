from models.router_provider import get_router
from dotenv import load_dotenv

load_dotenv()

router = get_router()


def analyze_failure(failure_details):

    prompt = f"""
Analyze the following QA automation test failure.

Failure Details:
{failure_details}

Provide:

1. Failure summary
2. Probable root cause
3. Failure category
4. Suggested fix
5. Recommended next testing action

Failure categories may include:
- Application defect
- Locator issue
- Test data issue
- Environment issue
- Timing / synchronization issue
- Configuration issue
- Automation framework issue
- API issue

Return the analysis in a clear structured format.
"""

    response = router.generate(prompt)

    return response.strip()