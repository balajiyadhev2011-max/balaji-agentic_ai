from models.ollama_llm import OllamaLLM
from models.gemini_llm import GeminiLLM


class LLMRouter:

    def __init__(self):
        print("LLMRouter created:", id(self))

        self.gemini = GeminiLLM()
        self.ollama = OllamaLLM()

        self.gemini_available = True

    def prepare_prompt(self, input_data):

        if isinstance(input_data, list):
            return input_data

        return [
            {
                "role": "user",
                "content": input_data
            }
        ]

    def generate(self, input_data):

        messages = self.prepare_prompt(input_data)

        if self.gemini_available:

            try:
                print("Using Gemini")

                return self.gemini.generate(messages)

            except Exception as e:

                error_text = str(e)

                print("Gemini failed:", error_text)

                print("Disabling Gemini for this router instance.")

                self.gemini_available = False

        print("Using Ollama")

        return self.ollama.generate(messages)