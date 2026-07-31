from models.llm_router import LLMRouter
from dotenv import load_dotenv
import os
from google.genai.types import Environment


load_dotenv()

router = LLMRouter()
def test_plan_generator(project_details):
    prompt = f"""
Create a complete Test plan.

Project details:
{project_details}

Include:
Scope
testing types
Environment
Entry Criteria
Exit Criteria
Risks
"""
    response = router.generate(prompt)
    return response.text