import faiss
import numpy as np
from rag.embeddings import create_embedding
from rag.chunker import create_chunks


from pathlib import Path


DOCUMENT_PATH = Path("rag/documents/bala.txt")


def build_vector_store():
    
    if not DOCUMENT_PATH.exists():
        raise FileNotFoundError(
            f"Knowledge base not found: {DOCUMENT_PATH}"
    )
    content = DOCUMENT_PATH.read_text(encoding="utf-8")
    chunks = create_chunks(content)

    vectors = []

    for chunk in chunks:
        embedding = create_embedding(chunk)
        vectors.append(embedding)

    vectors = np.array(vectors).astype("float32")

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(vectors)

    return index, chunks
