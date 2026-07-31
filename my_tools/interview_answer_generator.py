
from dotenv import load_dotenv
import os

from models.llm_router import LLMRouter



load_dotenv()

router = LLMRouter

def interview_answer_generator(question, profile):
    prompt = f"""
Generate personalized interview answer.

Profile:
{profile}

question:
{question}
"""
    response = router.generate(prompt)
    return response.text