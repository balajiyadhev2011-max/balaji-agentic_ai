from models.llm_router import LLMRouter
from dotenv import load_dotenv
import os



load_dotenv()

router = LLMRouter()

def email_generator(content):
    prompt = f"""
Convert this content into a professional email.

Content:
{content}
"""

    response = router.generate(prompt)
    return response