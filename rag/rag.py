from google import genai
from dotenv import load_dotenv
import os
from vector_store import build_vector_store
from retriever import retrieve
from rag.embeddings import create_embedding
from rag.chunker import create_chunks

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

index, chunks = build_vector_store()

while True:

    question = input("Ask:")

    if question.lower() == "exit":
        print("Bye Bala!")
        break

    results = retrieve(index=index, chunks=chunks, question=question, k=2)
    context = "\n\n".join(results)

    prompt = f"""
Answer ONLY using the context below.

    context:
    {context}

    question:
    {question}

If the answer is not present in the context,
say "I don't know based on the provided context."
"""
    response = client.models.generate_content(
        model="gemini-flash-latest", contents=prompt
    )
    print(response.text)
