from pathlib import Path
from datetime import datetime
from openpyxl import Workbook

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
    output_dir = Path("outputs")
    
    output_dir.mkdir(exist_ok=True)

    file_name = output_dir / f"Bug_Report_{datetime.now():%Y%m%d_%H%M%S}.xlsx"

    workbook.save(file_name)

    return str(file_name)