import ollama


class OllamaLLM:

    def __init__(self):
        self.model = "llama3.2"


    def generate(self, messages):

        response = ollama.chat(
            model=self.model,
            messages=messages
        )

        return response["message"]["content"]