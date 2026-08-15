from my_tools.tool_router import execute_tool


def run_qa_execution(framework="selenium"):
    """
    Execute automation tests, analyze failures,
    and create a Jira bug when an application defect
    is identified.
    """

    if framework.lower() == "selenium":
        execution = execute_tool(
            "execute_selenium_tests"
        )

    elif framework.lower() == "playwright":
        execution = execute_tool(
            "execute_playwright_tests"
        )

    else:
        raise ValueError(
            f"Unsupported framework: {framework}"
        )

    # -----------------------------
    # Test execution successful
    # -----------------------------

    if execution["success"]:
        return {
            "status": "PASSED",
            "framework": execution["framework"],
            "tests_run": execution["tests_run"],
            "failures": execution["failures"],
            "errors": execution["errors"],
            "skipped": execution["skipped"],
            "bug_created": False
        }

    # -----------------------------
    # Test execution failed
    # -----------------------------

    failure_details = execution["output"]

    analysis = execute_tool(
        "analyze_failure",
        failure_details=failure_details
    )

    # -----------------------------
    # Check whether failure is
    # an application defect
    # -----------------------------

    is_application_defect = (
        "application defect" in analysis.lower()
    )

    bug = None

    if is_application_defect:

        bug = execute_tool(
            "jira_create_issue",
            project_key="KAN",
            summary="Automation Test Failure - Application Defect",
            description=(
                f"Automation test execution failed.\n\n"
                f"Framework: {execution['framework']}\n"
                f"Tests Run: {execution['tests_run']}\n"
                f"Failures: {execution['failures']}\n"
                f"Errors: {execution['errors']}\n\n"
                f"Failure Analysis:\n{analysis}"
            ),
            issue_type="Bug"
        )

    return {
        "status": "FAILED",
        "framework": execution["framework"],
        "tests_run": execution["tests_run"],
        "failures": execution["failures"],
        "errors": execution["errors"],
        "skipped": execution["skipped"],
        "failure_analysis": analysis,
        "application_defect": is_application_defect,
        "bug_created": bug is not None,
        "jira_bug": bug
    }