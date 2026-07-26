from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client =genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def bug_report_generator(description):
    prompt = f"""
Create a professional bug report.

Issue:
{description}

Include:
Title
Steps to reproduce
Expected result
Actual result
Severity
Priority
"""
    response=client.models.generate_content(
        model= "gemini-flash-latest",
        contents = prompt
    )
    return response.text