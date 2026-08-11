from models.router_provider import get_router


def jira_qa_analyzer(qa_context, router=None):

    if router is None:
        router = get_router()

    prompt = f"""
You are a Senior QA Engineer with 10+ years of experience.

Analyze the following Jira story as an experienced QA professional.

JIRA CONTEXT:
{qa_context}

Your analysis must identify:

1. Requirement understanding
2. Functional scenarios
3. Positive test scenarios
4. Negative test scenarios
5. Boundary and edge cases
6. Validation points
7. Business-rule risks
8. Data validation requirements
9. API testing considerations if applicable
10. UI testing considerations if applicable
11. Automation candidates
12. Missing or ambiguous requirements
13. Questions that should be clarified with the developer/product owner
14. Recommended test coverage

Important rules:

- Do not invent requirements.
- Clearly distinguish confirmed requirements from assumptions.
- Use information from the Jira context.
- Consider comments as additional requirements when present.
- Consider linked issues when present.
- Consider attachments when information is available.
- Think like a senior QA engineer, not like a generic chatbot.
- If the requirement is incomplete, explicitly identify what is missing.
- Do not generate test code yet.
- Do not create Jira issues.
- Return a structured QA analysis.

Return the analysis in clear sections.
"""

    return router.generate(prompt)