import json

class Memory:

    def __init__(self):
        self.file="memory/user_memory.json"

    def load_memory(self):
        with open(self.file,"r")as f:
            return json.load(f)

    def save_memory(self,data):

        with open(self.file,"w")as f:
            json.dump(data,f,indent=4)            