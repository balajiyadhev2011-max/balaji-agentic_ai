import subprocess
import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _build_result(framework, result):

    output = (
        result.stdout
        + "\n"
        + result.stderr
    )

    # =========================================================
    # Default values
    # =========================================================

    tests_run = None
    failures = None
    errors = None
    skipped = None

    # =========================================================
    # Maven TestNG result
    #
    # Tests run: 9, Failures: 0, Errors: 0, Skipped: 0
    # =========================================================

    match = re.search(
        r"Tests run:\s*(\d+),\s*"
        r"Failures:\s*(\d+),\s*"
        r"Errors:\s*(\d+),\s*"
        r"Skipped:\s*(\d+)",
        output
    )

    if match:

        tests_run = int(
            match.group(1)
        )

        failures = int(
            match.group(2)
        )

        errors = int(
            match.group(3)
        )

        skipped = int(
            match.group(4)
        )

    # =========================================================
    # Determine success
    # =========================================================

    success = (
        result.returncode == 0
    )

    # If test summary exists, verify actual test result
    if (
        tests_run is not None
        and failures is not None
        and errors is not None
    ):

        success = (
            result.returncode == 0
            and failures == 0
            and errors == 0
        )

    return {
        "framework": framework,
        "success": success,
        "exit_code": result.returncode,
        "tests_run": tests_run,
        "failures": failures,
        "errors": errors,
        "skipped": skipped,
        "output": output
    }


def _execute_command(
    command,
    project_dir,
    framework
):

    try:

        result = subprocess.run(
            command,
            cwd=project_dir,
            capture_output=True,
            text=True
        )

        return _build_result(
            framework,
            result
        )

    except FileNotFoundError as e:

        return {
            "framework": framework,
            "success": False,
            "exit_code": None,
            "tests_run": None,
            "failures": None,
            "errors": None,
            "skipped": None,
            "output": (
                f"Command execution failed: {e}"
            )
        }

    except Exception as e:

        return {
            "framework": framework,
            "success": False,
            "exit_code": None,
            "tests_run": None,
            "failures": None,
            "errors": None,
            "skipped": None,
            "output": (
                f"Unexpected test execution error: {e}"
            )
        }


def execute_selenium_tests():

    project_dir = (
        PROJECT_ROOT
        / "qa_automation"
        / "java_selenium"
    )

    return _execute_command(
        ["mvn.cmd", "test"],
        project_dir,
        "Selenium"
    )


def execute_playwright_tests():

    project_dir = (
        PROJECT_ROOT
        / "qa_automation"
        / "playwright"
    )

    return _execute_command(
        ["npx", "playwright", "test"],
        project_dir,
        "Playwright"
    )