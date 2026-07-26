from google import genai
from dotenv import load_dotenv
import os

from google.genai.types import Environment


load_dotenv()

client= genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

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
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents = prompt
    )
    return response.text