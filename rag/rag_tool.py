from google import genai
from rag.vector_store import build_vector_store
from rag.retriever import retrieve
from google.genai import types


rag_function = types.FunctionDeclaration(
    name="rag_search",
    description="Search Bala's knowledge base and answer question about his profile, skills and experience.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "question": {
                "type": "STRING",
                "description": "question to search in knowledge base",
            }
        },
        "required": ["question"],
    },
)

index, chunks = build_vector_store()


def rag_search(question):
    results = retrieve(index=index, chunks=chunks, question=question, k=2)
    context = "\n\n".join(results)
    return context
