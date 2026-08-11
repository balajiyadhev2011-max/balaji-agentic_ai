from openpyxl import Workbook
from pathlib import Path


def export_test_cases(test_cases):

    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "test_cases.xlsx"

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Test Cases"

    headers = [
        "Test Case ID",
        "Test Scenario",
        "Test Steps",
        "Test Data",
        "Expected Result"
    ]

    sheet.append(headers)

    for index, test_case in enumerate(test_cases, start=1):

        sheet.append([
            f"TC_{index:03d}",
            test_case.get("test_name", ""),
            " → ".join(test_case.get("test_steps", [])),
            test_case.get("test_data", ""),
            test_case.get("expected_result", "")
        ])

    workbook.save(file_path)

    return str(file_path)