import numpy as np
from rag.embeddings import create_embedding
from rag.chunker import create_chunks


def retrieve(index, chunks, question, k=2):
    query_embedding = create_embedding(question)

    query_vector = np.array([query_embedding], dtype="float32")

    (
        distances,
        indices,
    ) = index.search(query_vector, k)
    results = [chunks[i] for i in indices[0]]
    return results
