from google import genai
from dotenv import load_dotenv
from agents.agent import Agent
from execution import context_manager
from rag.embeddings import create_embedding
from rag.chunker import create_chunks
import os
from memory.extractor import MemoryExtractor

from execution.executor import Executor
from execution.context_manager import ContextManager



# extractor = MemoryExtractor(router)
context_manager = ContextManager()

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
