from models.llm_router import LLMRouter

llm= LLMRouter()

response = llm.generate([
     {
        "role": "user",
        "content": "Explain agent AI in simple words"
    }
])

print(response)