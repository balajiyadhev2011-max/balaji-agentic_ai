import os
from dotenv import load_dotenv
from google import genai


class GeminiLLM:


    def __init__(self):

        load_dotenv()

        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        self.model = "gemini-flash-latest"



    def generate(self, messages):


        prompt = "\n".join(
            [
                f"{msg['role']}: {msg['content']}"
                for msg in messages
            ]
        )


        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )


        return response.text