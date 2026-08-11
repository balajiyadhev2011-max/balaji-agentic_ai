
from pathlib import Path
import re


TEST_DIR = Path(
    "qa_automation/java_selenium/src/test/java/com/balaji/framework/tests"
)


def write_selenium_test(test_name, java_code):

    TEST_DIR.mkdir(parents=True, exist_ok=True)

    class_name = "".join(
        word.capitalize()
        for word in test_name.split()
    ) + "Test"

    file_path = TEST_DIR / f"{class_name}.java"

    # Remove markdown fences
    java_code = re.sub(r"```(?:java)?", "", java_code)
    java_code = java_code.strip()

    # Remove accidental package/class wrappers if LLM returns them
    if "public class " in java_code:
        java_code = java_code[
            java_code.find("@Test")
            if "@Test" in java_code
            else 0:
        ]

    # Extract imports if LLM generated any
    imports = []
    for line in java_code.splitlines():
        if line.strip().startswith("import "):
            imports.append(line.strip())

    # Remove imports from method body
    java_code = "\n".join(
        line
        for line in java_code.splitlines()
        if not line.strip().startswith("import ")
    ).strip()

    # Default imports required by our Selenium TestNG framework
    default_imports = [
        "import org.testng.Assert;",
        "import org.testng.annotations.Test;",
        "import com.balaji.framework.driver.DriverFactory;"
    ]

    all_imports = default_imports + imports

    # Remove duplicate imports
    all_imports = list(dict.fromkeys(all_imports))

    content = f"""package com.balaji.framework.tests;

import org.testng.Assert;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;

import com.balaji.framework.pages.LoginPage;
import com.balaji.framework.driver.DriverFactory;

public class {class_name} {{

    @BeforeMethod
    public void setUp() {{
        DriverFactory.initDriver();
    }}

{java_code}

    @AfterMethod
    public void tearDown() {{
        DriverFactory.quitDriver();
    }}

}}
"""

    file_path.write_text(content, encoding="utf-8")

    return str(file_path)
