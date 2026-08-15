import json
import re

from models.router_provider import get_router
from dotenv import load_dotenv

load_dotenv()

router = get_router()


# =========================================================
# Allowed LoginPage API
# =========================================================

ALLOWED_LOGIN_PAGE_METHODS = {
    "open",
    "enterUsername",
    "enterPassword",
    "clickLogin",
    "isSecureAreaDisplayed",
}


# =========================================================
# Java string helper
# =========================================================

def java_string(value):
    """
    Convert Python value into a safe Java string literal.
    """
    return json.dumps(
        str(value),
        ensure_ascii=False
    )


# =========================================================
# Validate generated Selenium code
# =========================================================

def validate_selenium_code(code, test_data):

    errors = []

    # ---------------------------------------------------------
    # Basic validation
    # ---------------------------------------------------------

    if not code or not code.strip():
        errors.append("Generated Java code is empty.")

        return False, errors

    # ---------------------------------------------------------
    # Forbidden patterns
    # ---------------------------------------------------------

    forbidden_patterns = {
        "for (": "Loops are not allowed.",
        "while (": "Loops are not allowed.",
        "DataProvider": "DataProvider is not allowed.",
        "public static void main": "main method is not allowed.",
        "@BeforeMethod": "@BeforeMethod is not allowed.",
        "@AfterMethod": "@AfterMethod is not allowed.",
        "clickForgotPassword": (
            "Forgot Password functionality is not supported "
            "by LoginPage."
        ),
        "isForgotPasswordPageDisplayed": (
            "Forgot Password functionality is not supported "
            "by LoginPage."
        ),
        "getUsername(": "getUsername() is not allowed.",
        "getPassword(": "getPassword() is not allowed.",
        "getErrorMessage(": "getErrorMessage() is not allowed.",
        "isErrorMessageDisplayed(": (
            "isErrorMessageDisplayed() is not allowed."
        ),
    }

    for pattern, message in forbidden_patterns.items():

        if pattern in code:
            errors.append(message)

    # ---------------------------------------------------------
    # Required framework structure
    # ---------------------------------------------------------

    required_strings = {
        "package com.balaji.framework.tests;":
            "Correct package declaration is missing.",

        "public class GeneratedLoginTest extends BaseTest":
            "GeneratedLoginTest must extend BaseTest.",

        "import org.testng.Assert;":
            "TestNG Assert import is missing.",

        "import org.testng.annotations.Test;":
            "TestNG Test import is missing.",

        "import com.balaji.framework.pages.LoginPage;":
            "LoginPage import is missing.",

        "import com.balaji.framework.driver.DriverFactory;":
            "DriverFactory import is missing.",

        "import com.balaji.framework.base.BaseTest;":
            "BaseTest import is missing.",
    }

    for required, message in required_strings.items():

        if required not in code:
            errors.append(message)

    # ---------------------------------------------------------
    # Class name validation
    # ---------------------------------------------------------

    class_matches = re.findall(
        r"\bpublic\s+class\s+([A-Za-z_][A-Za-z0-9_]*)",
        code
    )

    if not class_matches:

        errors.append(
            "Generated Java class was not found."
        )

    else:

        if class_matches[0] != "GeneratedLoginTest":

            errors.append(
                "Generated class must be GeneratedLoginTest."
            )

    # ---------------------------------------------------------
    # LoginPage method validation
    # ---------------------------------------------------------

    method_calls = re.findall(
        r"\bloginPage\.([A-Za-z_][A-Za-z0-9_]*)\s*\(",
        code
    )

    for method in method_calls:

        if method not in ALLOWED_LOGIN_PAGE_METHODS:

            errors.append(
                f"Unsupported LoginPage method generated: "
                f"loginPage.{method}()"
            )

    # ---------------------------------------------------------
    # Test count validation
    # ---------------------------------------------------------

    test_count = len(
        re.findall(
            r"@Test\b",
            code
        )
    )

    expected_test_count = len(test_data)

    if test_count != expected_test_count:

        errors.append(
            f"Expected {expected_test_count} tests, "
            f"but generated {test_count} tests."
        )

    # ---------------------------------------------------------
    # Test method count validation
    # ---------------------------------------------------------

    test_methods = re.findall(
        r"@Test\s+public\s+void\s+"
        r"([A-Za-z_][A-Za-z0-9_]*)\s*\(",
        code
    )

    if len(test_methods) != expected_test_count:

        errors.append(
            f"Expected {expected_test_count} test methods, "
            f"but generated {len(test_methods)}."
        )

    # ---------------------------------------------------------
    # Unique test method names
    # ---------------------------------------------------------

    if len(test_methods) != len(set(test_methods)):

        errors.append(
            "Generated test method names are not unique."
        )

    # ---------------------------------------------------------
    # Every test must create LoginPage
    # ---------------------------------------------------------

    login_page_instances = code.count(
        "new LoginPage(DriverFactory.getDriver())"
    )

    if login_page_instances != expected_test_count:

        errors.append(
            f"Expected {expected_test_count} LoginPage instances, "
            f"but generated {login_page_instances}."
        )

    # ---------------------------------------------------------
    # Validate each test-data record
    # ---------------------------------------------------------

    for index, record in enumerate(
        test_data,
        start=1
    ):

        if not isinstance(record, dict):

            errors.append(
                f"Test data record {index} is not a dictionary."
            )

            continue

        test_name = str(
            record.get("test_name", "")
        )

        username = str(
            record.get("username", "")
        )

        password = str(
            record.get("password", "")
        )

        expected_secure_area = bool(
            record.get(
                "expectedSecureArea",
                False
            )
        )

        # -----------------------------------------------------
        # Exact username
        # -----------------------------------------------------

        expected_username_call = (
            f"loginPage.enterUsername("
            f"{java_string(username)})"
        )

        if expected_username_call not in code:

            errors.append(
                f"Username not found exactly for "
                f"test '{test_name}': {username}"
            )

        # -----------------------------------------------------
        # Exact password
        # -----------------------------------------------------

        expected_password_call = (
            f"loginPage.enterPassword("
            f"{java_string(password)})"
        )

        if expected_password_call not in code:

            errors.append(
                f"Password not found exactly for "
                f"test '{test_name}': {password}"
            )

        # -----------------------------------------------------
        # Required login flow
        # -----------------------------------------------------

        if "loginPage.open();" not in code:

            errors.append(
                f"loginPage.open() missing for: {test_name}"
            )

        if "loginPage.clickLogin();" not in code:

            errors.append(
                f"loginPage.clickLogin() missing for: {test_name}"
            )

        if (
            "loginPage.isSecureAreaDisplayed();"
            not in code
        ) and (
            "loginPage.isSecureAreaDisplayed()"
            not in code
        ):

            errors.append(
                f"isSecureAreaDisplayed() missing for: "
                f"{test_name}"
            )

        # -----------------------------------------------------
        # Expected assertion
        # -----------------------------------------------------

        if expected_secure_area:

            if "Assert.assertTrue(" not in code:

                errors.append(
                    f"Assert.assertTrue() missing for: "
                    f"{test_name}"
                )

        else:

            if "Assert.assertFalse(" not in code:

                errors.append(
                    f"Assert.assertFalse() missing for: "
                    f"{test_name}"
                )

    # ---------------------------------------------------------
    # Return validation result
    # ---------------------------------------------------------

    if errors:

        return False, errors

    return True, []


# =========================================================
# Generate Selenium Test
# =========================================================

def generate_selenium_test(
    test_case,
    test_data
):

    # =========================================================
    # Convert test case to JSON
    # =========================================================

    if isinstance(
        test_case,
        (list, dict)
    ):

        test_case = json.dumps(
            test_case,
            indent=2,
            ensure_ascii=False
        )

    # =========================================================
    # Convert test data JSON string
    # =========================================================

    if isinstance(test_data, str):

        try:

            test_data = json.loads(
                test_data
            )

        except json.JSONDecodeError as exc:

            raise ValueError(
                "test_data contains invalid JSON."
            ) from exc

    # =========================================================
    # Handle tool result wrapper
    # =========================================================

    if isinstance(test_data, dict):

        wrapped_data = test_data.get(
            "test_data"
        )

        if isinstance(
            wrapped_data,
            list
        ):

            test_data = wrapped_data

        else:

            test_data = [
                test_data
            ]

    # =========================================================
    # Final structure validation
    # =========================================================

    if not isinstance(
        test_data,
        list
    ):

        raise ValueError(
            "test_data must be a list of records."
        )

    if not test_data:

        raise ValueError(
            "test_data cannot be empty."
        )

    # =========================================================
    # Normalize test data
    # =========================================================

    normalized_data = []

    for index, record in enumerate(
        test_data,
        start=1
    ):

        if not isinstance(
            record,
            dict
        ):

            raise ValueError(
                f"Test data record {index} "
                f"must be an object."
            )

        test_name = str(
            record.get(
                "test_name",
                ""
            )
        )

        username = str(
            record.get(
                "username",
                ""
            )
        )

        password = str(
            record.get(
                "password",
                ""
            )
        )

        expected = str(
            record.get(
                "expected",
                ""
            )
        )

        if not test_name:

            raise ValueError(
                f"Test data record {index} "
                f"has empty test_name."
            )

        # -----------------------------------------------------
        # Deterministic expected result
        # -----------------------------------------------------

        expected_lower = (
            expected.lower()
        )

        expected_secure_area = (
            "successful" in expected_lower
            or "successfully logged" in expected_lower
            or "secure area" in expected_lower
        )

        normalized_record = {

            "test_name":
                test_name,

            "data_type":
                record.get(
                    "data_type",
                    ""
                ),

            "username":
                username,

            "password":
                password,

            "expected":
                expected,

            "expectedSecureArea":
                expected_secure_area,
        }

        normalized_data.append(
            normalized_record
        )

    # =========================================================
    # Convert normalized data to JSON
    # =========================================================

    test_data_json = json.dumps(
        normalized_data,
        indent=2,
        ensure_ascii=False
    )

    # =========================================================
    # LLM Prompt
    # =========================================================

    prompt = f"""
You are a Senior QA Automation Engineer with 10+ years of
Selenium and TestNG experience.

Generate Java Selenium TestNG automation tests using Page Object Model.

=========================================================
TEST CASES
=========================================================

{test_case}


=========================================================
TEST DATA
=========================================================

{test_data_json}


=========================================================
AVAILABLE LoginPage METHODS
=========================================================

You are STRICTLY LIMITED to these LoginPage methods:

- open()
- enterUsername(String)
- enterPassword(String)
- clickLogin()
- isSecureAreaDisplayed()

DO NOT use ANY other LoginPage method.

In particular, NEVER generate:

- clickForgotPassword()
- isForgotPasswordPageDisplayed()
- getUsername()
- getPassword()
- getErrorMessage()
- isErrorMessageDisplayed()


=========================================================
FRAMEWORK
=========================================================

BaseTest:
com.balaji.framework.base.BaseTest

LoginPage:
com.balaji.framework.pages.LoginPage

DriverFactory:
com.balaji.framework.driver.DriverFactory

TestNG Assert:
org.testng.Assert


=========================================================
MANDATORY RULES
=========================================================

1. Generate exactly ONE Java class.

2. Class name MUST be:

GeneratedLoginTest

3. Package MUST be:

package com.balaji.framework.tests;

4. GeneratedLoginTest MUST extend BaseTest.

5. Generate exactly ONE @Test method for every TEST DATA record.

6. Generate tests in EXACTLY the same order as TEST DATA.

7. Do NOT skip any TEST DATA record.

8. Do NOT create additional tests.

9. Every test MUST create its own LoginPage instance.

10. Every test MUST use:

new LoginPage(DriverFactory.getDriver());

11. Every test MUST call:

loginPage.open();

12. Every test MUST call:

loginPage.enterUsername(EXACT_USERNAME);

13. Every test MUST call:

loginPage.enterPassword(EXACT_PASSWORD);

14. Every test MUST call:

loginPage.clickLogin();

15. Every test MUST validate using:

loginPage.isSecureAreaDisplayed();

16. Use EXACT username from TEST DATA.

17. Use EXACT password from TEST DATA.

18. NEVER modify username.

19. NEVER modify password.

20. NEVER invent credentials.

21. Empty username MUST remain:

""

22. Empty password MUST remain:

""

23. Do NOT use loops.

24. Do NOT use while.

25. Do NOT use DataProvider.

26. Do NOT use external test data files.

27. Do NOT create helper methods.

28. Do NOT create main method.

29. Do NOT create @BeforeMethod.

30. Do NOT create @AfterMethod.

31. BaseTest already manages driver lifecycle.

32. Use TestNG Assert.

33. Do NOT invent LoginPage methods.

34. Do NOT use unsupported Selenium APIs through LoginPage.

35. Do NOT use placeholders.

36. Do NOT include markdown fences.

37. Do NOT include explanations.

38. Return ONLY valid Java source code.

39. Include all required imports.

40. Use unique Java test method names.

41. Use test_name to create meaningful Java method names.

42. Escape Java strings correctly.

43. Do not recalculate expectedSecureArea.

44. expectedSecureArea is already determined in TEST DATA.

45. Do NOT generate Forgot Password tests because LoginPage does not
support Forgot Password functionality.

46. Do NOT generate tests for functionality that is not represented by
the available LoginPage methods.


=========================================================
ASSERTION RULES
=========================================================

If expectedSecureArea is true:

Use:

Assert.assertTrue(
    loginPage.isSecureAreaDisplayed(),
    "Test failed"
);


If expectedSecureArea is false:

Use:

Assert.assertFalse(
    loginPage.isSecureAreaDisplayed(),
    "Test failed"
);


=========================================================
EXPECTED STRUCTURE
=========================================================

package com.balaji.framework.tests;

import org.testng.Assert;
import org.testng.annotations.Test;

import com.balaji.framework.pages.LoginPage;
import com.balaji.framework.driver.DriverFactory;
import com.balaji.framework.base.BaseTest;

public class GeneratedLoginTest extends BaseTest {{

    @Test
    public void validLoginTest() {{

        LoginPage loginPage =
                new LoginPage(DriverFactory.getDriver());

        loginPage.open();

        loginPage.enterUsername("tomsmith");
        loginPage.enterPassword("SuperSecretPassword!");

        loginPage.clickLogin();

        Assert.assertTrue(
                loginPage.isSecureAreaDisplayed(),
                "Valid login failed"
        );
    }}

}}


FINAL INSTRUCTION:

Return ONLY the complete Java source code.

Do not return Markdown.

Do not return explanations.

Do not invent methods.

Do not invent credentials.

Do not generate unsupported functionality.
"""

    # =========================================================
    # Generate code from LLM
    # =========================================================

    response = router.generate(
        prompt
    )

    if not response:

        raise ValueError(
            "LLM returned an empty Selenium code response."
        )

    text = response.strip()

    # =========================================================
    # Remove markdown fences if LLM ignores instruction
    # =========================================================

    lines = text.splitlines()

    cleaned_lines = [
        line
        for line in lines
        if not line.strip().startswith("```")
    ]

    text = "\n".join(
        cleaned_lines
    ).strip()

    # =========================================================
    # Start from package declaration
    # =========================================================

    package_declaration = (
        "package com.balaji.framework.tests;"
    )

    if package_declaration not in text:

        raise ValueError(
            "Generated Java code does not contain "
            "the required package declaration."
        )

    text = text[
        text.index(
            package_declaration
        ):
    ]

    # =========================================================
    # Keep only complete Java source
    # =========================================================

    last_brace = text.rfind("}")

    if last_brace == -1:

        raise ValueError(
            "Generated Java code does not contain "
            "a closing class brace."
        )

    text = text[
        :last_brace + 1
    ].strip()

    # =========================================================
    # Validate generated Selenium code
    # =========================================================

    is_valid, errors = validate_selenium_code(
        text,
        normalized_data
    )

    if not is_valid:

        print(
            "\nSelenium code validation FAILED:"
        )

        for error in errors:

            print(
                f"- {error}"
            )

        raise ValueError(
            "Generated Selenium code failed validation."
        )

    # =========================================================
    # Save ONLY after validation succeeds
    # =========================================================

    output_file = (
        "qa_automation/java_selenium/"
        "src/test/java/com/balaji/framework/tests/"
        "GeneratedLoginTest.java"
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text)

    print(
        f"Selenium test created: {output_file}"
    )

    print(
        f"Validated {len(normalized_data)} "
        f"Selenium tests successfully."
    )

    return text