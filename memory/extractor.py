import json
import os
from dotenv import load_dotenv
from google import genai

from memory.memory import Memory

load_dotenv()


class MemoryExtractor:

    def __init__(self):
        self.memory = Memory()

        self.client =genai.Client(
            api_key=os.getenv("Gemini_API_KEY")
        )

        self.model= "gemini-flash-latest"

    def add_memory(self, key, value):

        data =self.memory.load_memory()

        data[key] = value

        self.memory.save_memory(data)

        return f"Saved {key}: {value}"   
    def extract(self, user_input):

        prompt =f"""
you are a memory extraction system.

Extract only permanent user information

Examples:
"My Name is Bala"
{{"key":"name", "value":"Bala"}}

"My favourite language is Python"
{{"key":"favourite_language", "value":"Python"}}

"I live in chennai"
{{"key":"city", "value":"Chennai"}}

If there is nothing save return:

{{}}

User:
{user_input}

Return ONLY JSON.
"""
        response= self.client.models.generate_content(
          model= self.model,
          contents=prompt
       )
       
        text = response.text.strip()

        print("Extractor response:", text)

        if text == "{}":
           return
       
        try:
            data = json.loads(text)

            self.add_memory(
                data["key"],
                data["value"]
            )
        except Exception:
            pass