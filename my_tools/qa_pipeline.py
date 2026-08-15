from my_tools.test_executor import execute_selenium_tests
from my_tools.failure_analyzer import analyze_failure
from my_tools.bug_report_generator import bug_report_generator
from integrations.jira.jira_service import JiraService


def run_qa_pipeline():

    bug_report = None
    jira_bug = None

    print("=" * 10, "QA PIPELINE START", "=" * 10)

    # =========================================================
    # 1. Execute Selenium tests
    # =========================================================

    test_result = execute_selenium_tests()

    print(f"Framework: {test_result.get('framework')}")
    print(f"Tests Run: {test_result.get('tests_run')}")
    print(f"Failures: {test_result.get('failures')}")
    print(f"Errors: {test_result.get('errors')}")
    print(f"Skipped: {test_result.get('skipped')}")
    print(f"Success: {test_result.get('success')}")

    # =========================================================
    # 2. All tests passed
    # =========================================================

    if test_result.get("success") is True:

        print("✅ All tests passed.")
        print("No Jira bug required.")

        return {
            "success": True,
            "test_result": test_result,
            "failure_analysis": None,
            "bug_report": None,
            "jira_bug": None
        }

    # =========================================================
    # 3. Failure detected
    # =========================================================

    print("❌ Test failure detected.")

    failure_details = test_result.get(
        "output",
        "No failure output available."
    )

    # =========================================================
    # 4. AI failure analysis
    # =========================================================

    print("🤖 Analyzing failure...")

    try:

        failure_analysis = analyze_failure(
            failure_details
        )

    except Exception as e:

        print(
            "❌ Failure analysis failed:",
            e
        )

        return {
            "success": False,
            "test_result": test_result,
            "failure_analysis": {
                "success": False,
                "error": str(e)
            },
            "bug_report": None,
            "jira_bug": None
        }

    print("Failure Analysis:")
    print(failure_analysis)

    # =========================================================
    # 5. Get failure category
    # =========================================================

    category = failure_analysis.get("category")

    print(
        f"Failure Category: {category}"
    )

    # =========================================================
    # 6. Only Application defects continue
    # =========================================================

    if category != "Application defect":

        print(
            f"ℹ️ Failure category is '{category}'. "
            "No Jira issue created."
        )

        return {
            "success": False,
            "test_result": test_result,
            "failure_analysis": failure_analysis,
            "bug_report": None,
            "jira_bug": None
        }

    # =========================================================
    # 7. Application defect detected
    # =========================================================

    print("🐛 Application defect detected.")

    # =========================================================
    # 8. Generate bug report
    # =========================================================

    print("📝 Generating bug report...")

    try:

        bug_report = bug_report_generator(
            failure_analysis
        )

    except Exception as e:

        print(
            "❌ Bug report generation crashed:",
            e
        )

        return {
            "success": False,
            "test_result": test_result,
            "failure_analysis": failure_analysis,
            "bug_report": {
                "success": False,
                "error": str(e)
            },
            "jira_bug": None
        }

    print("Bug report result:")
    print(bug_report)

    # =========================================================
    # 9. Validate bug report result
    # =========================================================

    if not isinstance(bug_report, dict):

        print(
            "❌ Invalid bug report result."
        )

        print(
            "❌ Jira issue will NOT be created."
        )

        return {
            "success": False,
            "test_result": test_result,
            "failure_analysis": failure_analysis,
            "bug_report": {
                "success": False,
                "error": "Bug report result is not a dictionary"
            },
            "jira_bug": None
        }

    # =========================================================
    # 10. IMPORTANT:
    #     Check success field from bug report
    # =========================================================

    if bug_report.get("success") is not True:

        print(
            "❌ Bug report generation failed."
        )

        print(
            "Reason:",
            bug_report.get(
                "message",
                bug_report.get(
                    "error",
                    "Unknown error"
                )
            )
        )

        print(
            "❌ Jira issue will NOT be created."
        )

        return {
            "success": False,
            "test_result": test_result,
            "failure_analysis": failure_analysis,
            "bug_report": bug_report,
            "jira_bug": None
        }

    # =========================================================
    # 11. Validate bug_data
    # =========================================================

    bug_data = bug_report.get("bug_data")

    if not isinstance(bug_data, dict):

        print(
            "❌ Bug report succeeded but bug_data is invalid."
        )

        print(
            "❌ Jira issue will NOT be created."
        )

        return {
            "success": False,
            "test_result": test_result,
            "failure_analysis": failure_analysis,
            "bug_report": bug_report,
            "jira_bug": None
        }

    # =========================================================
    # 12. Create Jira issue
    # =========================================================

    print(
        "✅ Bug report generated successfully."
    )

    print(
        "🐛 Creating Jira issue..."
    )

    try:

        jira = JiraService()

        summary = bug_data.get(
            "title",
            "Automation Test Failure"
        )

        description = (
            f"Bug Description:\n"
            f"{bug_data.get('description', '')}\n\n"

            f"Steps to Reproduce:\n"
            f"{bug_data.get('steps', '')}\n\n"

            f"Expected Result:\n"
            f"{bug_data.get('expected', '')}\n\n"

            f"Actual Result:\n"
            f"{bug_data.get('actual', '')}\n\n"

            f"Severity:\n"
            f"{bug_data.get('severity', '')}\n\n"

            f"Priority:\n"
            f"{bug_data.get('priority', '')}"
        )

        jira_bug = jira.create_issue(
            project_key="KAN",
            summary=summary,
            description=description,
            issue_type="Story"
        )

        print(
            "🐛 Jira issue created:"
        )

        print(jira_bug)

    except Exception as e:

        print(
            "❌ Jira issue creation failed:",
            e
        )

        jira_bug = {
            "success": False,
            "error": str(e)
        }

    # =========================================================
    # 13. Final result
    # =========================================================

    return {
        "success": False,
        "test_result": test_result,
        "failure_analysis": failure_analysis,
        "bug_report": bug_report,
        "jira_bug": jira_bug
    }