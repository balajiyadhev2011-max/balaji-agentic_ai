import json
from dotenv import load_dotenv

from memory.memory import Memory

load_dotenv()


class MemoryExtractor:

    def __init__(self, router):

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
You are a memory extraction system.

Extract only permanent user information.

Examples:

"My Name is Bala"
{{"key":"name", "value":"Bala"}}

"My favourite language is Python"
{{"key":"favourite_language", "value":"Python"}}

"I live in Chennai"
{{"key":"city", "value":"Chennai"}}

If there is nothing to save, return:

{{}}

If user input is a question, return {{}}.

Do not extract information from assistant answers.
Do not guess names.

Only extract when user explicitly says:
"My name is..."
"I am..."
"I live in..."
"My favourite..."

Return ONLY valid JSON.

User:
{user_input}
"""

        try:

            text = self.router.generate(prompt)

            print("Extractor response:", text)

            if not text:
                return

            text = text.strip()

            if text.startswith("```"):

                text = text.replace("```json", "", 1)
                text = text.replace("```", "", 1)
                text = text.strip()

            data = json.loads(text)

            if not data:
                return

            allowed_keys = {
                "name",
                "city",
                "role",
                "experience",
                "favourite_language",
                "favourite_editor",
                "favourite_food"
            }

            key = data.get("key")
            value = data.get("value")

            if key not in allowed_keys:

                print("Rejected memory:", data)

                return

            if not value:

                return

            if key == "name":

                value = str(value).strip().lower()

                if not user_input.lower().startswith(
                    ("my name is", "i am")
                ):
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

            self.add_memory(key, value)

            print(
                f"Memory saved: {key} = {value}"
            )

        except json.JSONDecodeError as e:

            print(
                "Invalid JSON from memory extractor:",
                e
            )

            print(
                "Raw extractor response:",
                text
            )

            return

        except Exception as e:

            print(
                "Memory extraction failed:",
                e
            )

            return