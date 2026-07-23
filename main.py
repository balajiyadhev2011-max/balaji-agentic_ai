from google import genai
from dotenv import load_dotenv
from agents.agent import Agent
from rag.embeddings import create_embedding
from rag.chunker import create_chunks
import os

print("IMPORT SUCCESS")
print(Agent)
print("Before Agent")
agent = Agent()

print("After Agent")


while True:
    user_input = input("you: ")

    if user_input.lower() == "exit":
        print("Bye bala")
        break

    answer = agent.run(user_input)

    print("BK:", answer)
