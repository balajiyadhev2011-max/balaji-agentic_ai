
from dotenv import load_dotenv

from models.router_provider import get_router


load_dotenv()

router = get_router()

def email_generator(content):
    prompt = f"""
Convert this content into a professional email.

Content:
{content}
"""

    response = router.generate(prompt)
    return response