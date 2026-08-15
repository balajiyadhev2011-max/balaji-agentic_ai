from models.ollama_llm import OllamaLLM
from models.gemini_llm import GeminiLLM
from models.huggingface_llm import HuggingFaceLLM


class LLMRouter:

    def __init__(self):
        print("LLMRouter created:", id(self))

        self.gemini = GeminiLLM()
        self.ollama = OllamaLLM()
        self.huggingface = HuggingFaceLLM()

    def prepare_prompt(self, input_data):

        if isinstance(input_data, list):
            return input_data

        return [
            {
                "role": "user",
                "content": input_data
            }
        ]

    def select_provider(self, input_data):

        if isinstance(input_data, list):
            text = " ".join(
                message.get("content", "")
                for message in input_data
            ).lower()
        else:
            text = str(input_data).lower()

        # Test automation tasks → Hugging Face
        test_keywords = [
            "test case",
            "test cases",
            "test data",
            "selenium",
            "playwright",
            "automation test",
            "generate test"
        ]

        if any(keyword in text for keyword in test_keywords):
            return "huggingface"

        # Complex QA / Jira / analysis → Gemini
        complex_keywords = [
            "jira",
            "qa analysis",
            "analyze",
            "analysis",
            "requirements",
            "bug report",
            "test plan"
        ]

        if any(keyword in text for keyword in complex_keywords):
            return "gemini"

        # Simple/general tasks → Ollama
        return "ollama"

    def generate(self, input_data):

        messages = self.prepare_prompt(input_data)

        provider = self.select_provider(messages)

        print("Selected LLM:", provider)

        try:

            if provider == "huggingface":
                return self.huggingface.generate(messages)

            if provider == "gemini":
                return self.gemini.generate(messages)

            return self.ollama.generate(messages)

        except Exception as e:

            print(f"{provider} failed:", e)

            # Fallback chain
            providers = [
                ("ollama", self.ollama),
                ("huggingface", self.huggingface),
                ("gemini", self.gemini)
            ]

            for name, llm in providers:

                if name == provider:
                    continue

                try:
                    print("Fallback LLM:", name)
                    return llm.generate(messages)

                except Exception as fallback_error:
                    print(
                        f"{name} failed:",
                        fallback_error
                    )

            raise RuntimeError(
                "All LLM providers failed."
            )