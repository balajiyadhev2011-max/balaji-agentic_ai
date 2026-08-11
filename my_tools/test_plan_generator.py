from models.router_provider import get_router
from dotenv import load_dotenv




load_dotenv()

router = get_router()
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