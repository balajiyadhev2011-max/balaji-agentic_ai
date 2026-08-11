from models.router_provider import get_router
from dotenv import load_dotenv

load_dotenv()

router = get_router()


def generate_api_test(requirement):

    prompt = f"""
Generate API test cases for the following requirement.

Requirement:
{requirement}

Generate a valid Postman Collection v2.1 JSON.

Requirements:
- Include positive and negative API test cases.
- Include HTTP method.
- Include endpoint.
- Include headers when required.
- Include request body when required.
- Include Postman test scripts for status code validation.
- Include response validation where applicable.
- Use {{baseUrl}} as the base URL.
- Do not invent a real API domain.
- If the endpoint is not provided, use {{baseUrl}}/login.
- Return ONLY valid JSON.
- Do not return Python code.
- Do not return pytest code.
- Do not return requests code.
- Do not use markdown code fences.

Expected structure:

{{
  "info": {{
    "name": "Login API Tests",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  }},
  "item": []
}}
"""

    response = router.generate(prompt)

    return response.strip()