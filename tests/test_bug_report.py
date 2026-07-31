from my_tools.bug_report_generator import bug_report_generator
from models.llm_router import LLMRouter

router = LLMRouter()

result = bug_report_generator(
    "Login page user cannot login with valid credentials", 
    router
)

print(result)