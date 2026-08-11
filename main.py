
from agents.agent import Agent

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
