from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client= genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def create_resume(profile):
    
    print("PROFILE RECEIVED:")
    print(profile)
    prompt = f"""

Create an ATS frinedly resume.

profile:
{profile}
"""
    response= client.models.generate_content(
      model="gemini-flash-latest",
      contents = prompt
   )

    return response.text