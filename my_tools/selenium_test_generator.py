
from models.router_provider import get_router
from dotenv import load_dotenv

load_dotenv()

router = get_router()


def generate_selenium_test(test_case, test_data):

    prompt = f"""
Generate a Java Selenium TestNG @Test method.

TEST CASE:
{test_case}

TEST DATA:
{test_data}

LoginPage methods available ONLY:
- open()
- enterUsername(String)
- enterPassword(String)
- clickLogin()
- isSecureAreaDisplayed()

Rules:
- Use LoginPage
- Use DriverFactory.getDriver()
- Use TestNG Assert
- clickLogin() returns void
- Use the exact username from TEST DATA
- Use the exact password from TEST DATA
- Do NOT invent LoginPage methods
- Do NOT use getUsername()
- Do NOT use getPassword()
- Do NOT use getErrorMessage()
- Do NOT use isErrorMessageDisplayed()
- Do NOT use TEST_DATA variables
- Do NOT use placeholders
- Do NOT create extra methods
- Generate ONLY the @Test method
- Do NOT include markdown fences
- Do NOT include explanations

Expected output:

@Test
public void invalidLoginTest() {{
    LoginPage loginPage =
            new LoginPage(DriverFactory.getDriver());

    loginPage.open();

    loginPage.enterUsername("@#$%^&*()");
    loginPage.enterPassword("ValidPassword123!");

    loginPage.clickLogin();

    Assert.assertFalse(
            loginPage.isSecureAreaDisplayed(),
            "Invalid login was successful"
    );
}}
"""

    response = router.generate(prompt)

    text = response.strip()

    # Start from @Test
    if "@Test" in text:
        text = text[text.index("@Test"):]

    # Remove ALL markdown fence lines
    text = "\n".join(
        line for line in text.splitlines()
        if not line.strip().startswith("```")
    )

    # Keep only the Java method
    last_brace = text.rfind("}")

    if last_brace != -1:
        text = text[:last_brace + 1]

    return text.strip()
