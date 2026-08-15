import os

from dotenv import load_dotenv
from huggingface_hub import InferenceClient


load_dotenv()


class HuggingFaceLLM:

    def __init__(self):
        self.token = os.getenv("HF_API_TOKEN")

        if not self.token:
            raise ValueError(
                "HF_API_TOKEN is not configured in .env"
            )

        self.client = InferenceClient(
            api_key=self.token
        )

    def generate(self, messages):

        response = self.client.chat.completions.create(
            model="Qwen/Qwen2.5-7B-Instruct",
            messages=messages,
            max_tokens=4096,
            temperature=0.2
        )

        return response.choices[0].message.content