
from models.ollama_llm import OllamaLLM

llm= OllamaLLM()

response = llm.generate(
    "Explain Selenium WebDriver used for automation testing in simple words"
)
print(response)