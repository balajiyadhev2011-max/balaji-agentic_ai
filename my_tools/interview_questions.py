from models.router_provider import get_router
from dotenv import load_dotenv


load_dotenv()

router = get_router()
def interview_questions(profile):
    prompt=f"""
Generate 10 technical interview questions based on this profile.

Profile:
{profile}
"""

    response = router.generate(prompt)
    return response.text
