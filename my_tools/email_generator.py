from google import genai
from dotenv import load_dotenv
import os



load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def email_generator(content):
    prompt = f"""
Convert this content into a professional email.

Content:
{content}
"""

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents= prompt
    )
    return response.text