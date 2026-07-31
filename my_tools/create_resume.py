from models.llm_router import LLMRouter
from dotenv import load_dotenv
import os

load_dotenv()

router = LLMRouter()

def create_resume(profile):
    
    print("PROFILE RECEIVED:")
    print(profile)
    prompt = f"""

Create an ATS frinedly resume.

Use ONLY the information provided in the profile.
Do not invent company names, dates, achievements, percentages, or technologies that are not present in the profile.

profile:
{profile}
"""
    
    response = router.generate(prompt)


    return response