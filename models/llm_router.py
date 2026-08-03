
from models.ollama_llm import OllamaLLM
from models.gemini_llm import GeminiLLM

class LLMRouter:
    
    def __init__(self):
        print("LLMRouter created:", id(self))
        self.gemini = GeminiLLM()
        self.ollama =OllamaLLM()
        self.gemini_available = True

    def generate(self, prompt_or_messages):

        if isinstance(prompt_or_messages, list):
            prompt = prompt_or_messages[-1]["content"]
            
        else:
            prompt = prompt_or_messages

        if self.gemini_available:
       
            try:
                print("Using Gemini")
                return self.gemini.generate(prompt)

            except Exception as e:
                print("Gemini failed:",e)
                print("Switching to ollama")
                self.gemini_available = False

        print("Using Ollama")
        return self.ollama.generate(prompt)