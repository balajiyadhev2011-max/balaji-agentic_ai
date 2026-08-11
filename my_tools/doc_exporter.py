from docx import Document
from pathlib import Path

def export_document(content = "resume content"):

    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "resume.docx"

    doc = Document()

    doc.add_paragraph(content)

    doc.save(file_path)

    return str(file_path)

if __name__ == "__main__":

    result = export_document("Bala Resume Test")
    print(result)