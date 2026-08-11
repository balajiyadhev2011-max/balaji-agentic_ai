from my_tools.bug_report_generator import bug_report_generator
from models.router_provider import get_router

router = get_router()

result = bug_report_generator(
    "Login page user cannot login with valid credentials", 
    router
)

print(result)