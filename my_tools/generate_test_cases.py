from models.llm_router import LLMRouter
from dotenv import load_dotenv
import os

load_dotenv()

router =LLMRouter()
def generate_test_cases(profile):
    prompt=f"""
Generate test cases based on this profile/project.

Profile:
{profile}

Return:
- Functional test cases
- Edge cases
- Regression scenarios
"""

    response = router.generate(prompt)
    return response.text