from pathlib import Path


def create_chunks(text, chunk_size=2, overlap=1):

    paragraphs = text.split("\n\n")
    step = chunk_size - overlap

    chunks = []

    for i in range(0, len(paragraphs), step):
        chunk = paragraphs[i : i + chunk_size]

        chunks.append("\n".join(chunk))

    return chunks
