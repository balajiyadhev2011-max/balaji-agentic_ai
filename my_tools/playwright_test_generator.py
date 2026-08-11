from models.router_provider import get_router
from dotenv import load_dotenv

load_dotenv()

router = get_router()


def generate_playwright_test(test_case):

    prompt = f"""
Generate a Playwright automation test for the following test case.

Test Case:
{test_case}

Requirements:
- Use Playwright
- Use JavaScript
- Use Playwright Test
- Use Page Object Model
- Assume LoginPage already exists
- Use async/await
- Return ONLY JavaScript code
- Do not include markdown code fences
- Generate only the test method/block, not the complete project

Expected style:

test('Valid Login', async ({{ page }}) => {{

    const loginPage = new LoginPage(page);

    await loginPage.open();

    await loginPage.enterUsername('tomsmith');

    await loginPage.enterPassword('SuperSecretPassword!');

    await loginPage.clickLogin();

    await expect(loginPage.isSecureAreaDisplayed()).toBeTruthy();
}});
"""

    response = router.generate(prompt)

    return response.strip()