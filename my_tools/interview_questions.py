from models.llm_router import LLMRouter
from dotenv import load_dotenv
import os

load_dotenv()

router = LLMRouter()
def interview_questions(profile):
    prompt=f"""
Generate 10 technical interview questions based on this profile.

Profile:
{profile}
"""

    response = router.generate(prompt)
    return response.text
