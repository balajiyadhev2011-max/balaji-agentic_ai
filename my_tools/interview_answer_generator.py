from google import genai
from dotenv import load_dotenv
import os



load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def interview_answer_generator(question, profile):
    prompt = f"""
Generate personalized interview answer.

Profile:
{profile}

question:
{question}
"""
    response = client.models.generate_content(
        model= "gemini-flash-latest",
        contents= prompt
    )
    return response.text