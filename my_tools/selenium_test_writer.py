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

    # --------------------------------------------------
    # 1. Remove markdown fences
    # --------------------------------------------------
    lines = []

    for line in java_code.splitlines():
        if line.strip().startswith("```"):
            continue
        lines.append(line)

    java_code = "\n".join(lines).strip()

    # --------------------------------------------------
    # 2. Remove package/import/class wrappers
    #    if LLM accidentally returns them
    # --------------------------------------------------
    if "public class " in java_code:

        if "@Test" in java_code:
            java_code = java_code[java_code.index("@Test"):]

    # --------------------------------------------------
    # 3. Remove accidental imports from generated method
    # --------------------------------------------------
    java_code = "\n".join(
        line
        for line in java_code.splitlines()
        if not line.strip().startswith("import ")
    ).strip()

    # --------------------------------------------------
    # 4. Keep only one @Test method
    # --------------------------------------------------
    if "@Test" in java_code:
        java_code = java_code[java_code.index("@Test"):]

    # --------------------------------------------------
    # 5. Required framework imports
    # --------------------------------------------------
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