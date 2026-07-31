from my_tools.excel_generator import create_bug_excel

bug_data= {
    "id":"BUG-001",
    "module":"Login",
    "title":"user unable to login",
    "description":"valid credentials not working",
    "steps":"open login page\n2. Enter credentials",
    "expected":"user should login successfully",
    "actual":"login failed",
    "severity":"Critical",
    "priority":"High"
}

result = create_bug_excel(bug_data)

print(result)