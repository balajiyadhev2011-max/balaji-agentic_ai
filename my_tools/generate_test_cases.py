from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client =genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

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

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents= prompt
    )
    return response.text