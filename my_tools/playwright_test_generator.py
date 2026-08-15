import json

from models.router_provider import get_router
from dotenv import load_dotenv

load_dotenv()

router = get_router()


def generate_playwright_test(test_case, test_data):

    if isinstance(test_case, (list, dict)):
        test_case = json.dumps(test_case, indent=2)

    if isinstance(test_data, (list, dict)):
        test_data = json.dumps(test_data, indent=2)

    prompt = f"""
You are a Senior QA Automation Engineer.

Generate ONLY a Playwright JavaScript test block.

TEST CASE:
{test_case}

TEST DATA:
{test_data}

Available LoginPage methods ONLY:

- open()
- enterUsername(value)
- enterPassword(value)
- clickLogin()
- isSecureAreaDisplayed()

Rules:

1. Use JavaScript.
2. Use Playwright Test.
3. Use Page Object Model.
4. Use LoginPage.
5. Use async/await.
6. Use {{ page }}.
7. Use expect.
8. Use the EXACT username from TEST DATA.
9. Use the EXACT password from TEST DATA.
10. Never modify username or password.
11. Do NOT invent LoginPage methods.
12. Do NOT create LoginPage class.
13. Do NOT create extra functions.
14. Do NOT create imports.
15. Do NOT create configuration.
16. Do NOT create package.json.
17. Do NOT use placeholders.
18. Do NOT use markdown fences.
19. Do NOT include explanations.
20. Return ONLY one test block.

For expectedSecureArea=true:
expect(loginPage.isSecureAreaDisplayed()).toBeTruthy();

For expectedSecureArea=false:
expect(loginPage.isSecureAreaDisplayed()).toBeFalsy();

Expected structure:

test('validLoginTest', async ({{ page }}) => {{
    const loginPage = new LoginPage(page);

    await loginPage.open();

    await loginPage.enterUsername('EXACT_USERNAME');

    await loginPage.enterPassword('EXACT_PASSWORD');

    await loginPage.clickLogin();

    await expect(
        loginPage.isSecureAreaDisplayed()
    ).toBeTruthy();
}});
"""

    response = router.generate(prompt)

    text = response.strip()

    # Remove markdown fences
    text = "\n".join(
        line
        for line in text.splitlines()
        if not line.strip().startswith("```")
    )

    # Start from test(
    if "test(" in text:
        text = text[text.index("test("):]

    # Remove accidental trailing content
    last_brace = text.rfind("}")

    if last_brace != -1:
        text = text[:last_brace + 1]

    return text.strip()