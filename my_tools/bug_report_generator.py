from models.llm_router import LLMRouter
from dotenv import load_dotenv
from my_tools.excel_generator import create_bug_excel
import json


load_dotenv()
router = LLMRouter()

def bug_report_generator(description):
    prompt = f"""
Create a professional bug report.


Issue:
{description}

Return ONLY JSON.


Rules:
- No markdown
- No explanation
- No comments
- Return exactly one valid JSON object
- Ensure the JSON is syntactically valid

Include these fields:


{{
"id":"",
"module":"",
"title":"",
"description":"",
"steps":"",
"expected":"",
"actual":"",
"severity":"",
"priority":""
}}
"""
    response = router.generate(prompt)
    print("BUG JSON:")
    print(response)
    try:
        bug_data =json.loads(response)
    except json.JSONDecodeError:

        return "Failed to generate valid bug report JSON."
    file = create_bug_excel(bug_data)

    return {
        "success": True,
        "message": "Bug report created successfully.",
        "file": file
    }




    