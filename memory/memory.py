import json
from pathlib import Path

class Memory:

     def __init__(self):
        self.file = Path("memory/user_memory.json")

     def load_memory(self):

        if not self.file.exists():
            return{}

        try:        
           with self.file.open("r", encoding= "utf-8")as f:
            return json.load(f)
        
        except json.JSONDecodeError:
             return {}

     def save_memory(self, data):

        with self.file.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

