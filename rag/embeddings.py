from pathlib import Path
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def create_embedding(text):
    response = client.models.embed_content(model="gemini-embedding-001", contents=text)
    return response.embeddings[0].values


if __name__ == "__main__":
    text = "I am Bala QA Engineer"

    embedding = create_embedding(text)

    print("Embedding length:", len(embedding))
    print(embedding[:5])
