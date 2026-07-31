from execution.executor import Executor


executor = Executor()


plan = plan = [
    {
        "action": "bug_report_generator",
        "parameters": {
            "description": "Invalid credentials"
        },
        "output": "bug_report"
    },
    {
        "action": "email_generator",
        "parameters": {
            "content": "$bug_report"
        }
    }
]


result = executor.execute(plan)

print("\nEXECUTOR RESULT:")
print(result)


print("\nCONTEXT:")
print(executor.context_manager.all())