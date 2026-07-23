from pathlib import Path

DOCUMENT_PATH = Path("rag/documents")

for file in DOCUMENT_PATH.iterdir():
    if file.is_file():
        print(f"Reading: {file.name}")
        content = file.read_text(encoding="utf-8")
        print(content)
        print("-" * 50)
