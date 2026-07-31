import json
import os
from dotenv import load_dotenv


from memory.memory import Memory
from models.llm_router import LLMRouter

load_dotenv()


class MemoryExtractor:

    def __init__(self,router):
        
        self.memory = Memory()

        self.router = router
        print("Extractor Router:", id(self.router))

    def add_memory(self, key, value):

        data = self.memory.load_memory()

        data[key] = value

        self.memory.save_memory(data)

        return f"Saved {key}: {value}"

    def extract(self, user_input):
        print(">>> extract() called")

        prompt = f"""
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

Return ONLY JSON.

If user input is a question, return {{}}.

Do not extract information from assistant answers.
Do not guess names.
Only extract when user explicitly says:
"My name is..."
"I am..."
"I live in..."
"My favourite..."

User:
{user_input}

"""
        
        text = self.router.generate(prompt)

        
        print("Extractor response:", text)

        if text == "{}":
            return

        try:
            data = json.loads(text)

            allowed_keys = {
                "name",
                "city",
                "role",
                "experience",
                "favourite_language",
                "favourite_editor",
                "favourite_food"
            }

            if data.get("key") not in allowed_keys:
                return

            
            if data.get("key") == "name":
                value= data.get("value", "").strip().lower()

                if not user_input.lower().startswith(("my name is", "i am")):
                    return
                if value in {
                    "issue",
                    "problem",
                    "question",
                    "bug",
                    "assistant",
                    "user",
                    "unknown"
                }:
                 
                    return

                          
            self.add_memory(data["key"],data["value"])

        except Exception:
            pass
