from pathlib import Path
from datetime import datetime
from openpyxl import Workbook

def create_test_data_excel(test_data):
    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Test_Data"

    headers = [
        "Test Data ID",
        "Test Name",
        "Data Type",
        "Username",
        "Password",
        "Expected Result"
    ]

    sheet.append(headers)

    for index, data in enumerate(test_data, start=1):

        sheet.append([
            f"TD_{index:03d}",
            data.get("test_name", ""),
            data.get("data_type", ""),
            data.get("username", ""),
            data.get("password", ""),
            data.get("expected", "")
        ])

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    file_name = output_dir / (
        f"Test_Data_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    )

    workbook.save(file_name)

    print("Test data Excel created:", file_name)

    return str(file_name)

def create_bug_excel(bug_data):
    workbook = Workbook()

    sheet = workbook.active
    sheet.title ="Bug_report"

    headers= [
        "Bug Id",
        "Module",
        "Title",
        "Description",
        "Steps",
        "Expected",
        "Actual",
        "Severity",
        "Status",
        "priority"
    ]
    sheet.append(headers)

    sheet.append([
        bug_data["id"],
        bug_data["module"],
        bug_data["title"],
        bug_data["description"],
        bug_data["steps"],
        bug_data["expected"],
        bug_data["actual"],
        bug_data["severity"],
        bug_data["priority"],
        "open"
    ])

def create_test_cases_excel(test_cases):
    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Test_Cases"

    headers = [
        "Test Case ID",
        "Test Name",
        "Module",
        "Test Type",
        "Priority",
        "Test Steps",
        "Test Data",
        "Expected Result",
        "Status"
    ]

    sheet.append(headers)

    for index, test_case in enumerate(test_cases, start=1):

        steps = test_case.get("test_steps", [])

        if isinstance(steps, list):
            steps = "\n".join(
                f"{i}. {step}"
                for i, step in enumerate(steps, start=1)
            )

        sheet.append([
            f"TC_{index:03d}",
            test_case.get("test_name", ""),
            test_case.get("module", ""),
            test_case.get("test_type", ""),
            test_case.get("priority", ""),
            steps,
            test_case.get("test_data", ""),
            test_case.get("expected_result", ""),
            test_case.get("status", "Not Executed")
        ])

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    file_name = output_dir / (
        f"Test_Cases_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    )

    workbook.save(file_name)

    return str(file_name)