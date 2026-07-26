from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def interview_questions(profile):
    prompt=f"""
Generate 10 technical interview questions based on this profile.

Profile:
{profile}
"""

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents =prompt
    
    )
    return response.text
