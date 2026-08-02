
from dotenv import load_dotenv


load_dotenv()


def create_resume(profile, router):
    
    
    print("PROFILE RECEIVED:")
    print(profile)
    prompt = f"""

Create an ATS friendly resume.

Use ONLY the information provided in the profile.
Do not invent company names, dates, achievements, percentages, or technologies that are not present in the profile.

Profile:
{profile}
"""
   
    response = router.generate(prompt)

    return response