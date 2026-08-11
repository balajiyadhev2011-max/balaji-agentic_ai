
from models.ollama_llm import OllamaLLM

llm= OllamaLLM()

response = llm.generate([
    {
        "role": "user",
        "content": "..."
    }
])
    

print(response)