import subprocess
import re


def run_selenium_tests():

    project_path = "qa_automation/java_selenium"

    try:

        result = subprocess.run(
            ["mvn", "clean", "test"],
            cwd=project_path,
            capture_output=True,
            text=True
        )

        output = result.stdout + "\n" + result.stderr

        # ---------------------------------------------------------
        # Determine execution status
        # ---------------------------------------------------------

        success = result.returncode == 0

        # ---------------------------------------------------------
        # Extract Maven test summary
        # Example:
        # Tests run: 9, Failures: 1, Errors: 0, Skipped: 0
        # ---------------------------------------------------------

        summary_match = re.search(
            r"Tests run:\s*(\d+),\s*"
            r"Failures:\s*(\d+),\s*"
            r"Errors:\s*(\d+),\s*"
            r"Skipped:\s*(\d+)",
            output
        )

        if summary_match:

            tests_run = int(summary_match.group(1))
            failures = int(summary_match.group(2))
            errors = int(summary_match.group(3))
            skipped = int(summary_match.group(4))

        else:

            tests_run = 0
            failures = 0
            errors = 0
            skipped = 0

        # ---------------------------------------------------------
        # Extract failed test names
        # ---------------------------------------------------------

        failed_tests = []

        failure_matches = re.findall(
            r"\[ERROR\]\s+([A-Za-z0-9_]+)\.([A-Za-z0-9_]+)",
            output
        )

        for class_name, method_name in failure_matches:

            test_name = f"{class_name}.{method_name}"

            if test_name not in failed_tests:

                failed_tests.append(test_name)

        # ---------------------------------------------------------
        # Return structured result
        # ---------------------------------------------------------

        return {

            "success": success,

            "return_code": result.returncode,

            "tests_run": tests_run,

            "failures": failures,

            "errors": errors,

            "skipped": skipped,

            "failed_tests": failed_tests,

            "output": output
        }

    except Exception as e:

        return {

            "success": False,

            "return_code": -1,

            "tests_run": 0,

            "failures": 0,

            "errors": 1,

            "skipped": 0,

            "failed_tests": [],

            "output": str(e)
        }