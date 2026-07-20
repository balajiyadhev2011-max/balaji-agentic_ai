from google import genai
from google.genai import types
from my_tools.multiply_tool import multiply_function
from my_tools.add import add_function
from my_tools.division import division_function
from my_tools.subtract import subtract_function
from my_tools.tool_router import execute_tool
from memory.memory import Memory
from memory.extractor import MemoryExtractor

import os
from dotenv import load_dotenv


load_dotenv()

print("AGENT FILE LOADED")

class Agent:

    def __init__(self):

        print("AGENT INIT START")
        self.extractor= MemoryExtractor()

        self.client=genai.Client(
            api_key=os.getenv("Gemini_API_KEY")
        )    
        self.tool= types.Tool(
            function_declarations=[
            multiply_function,
            add_function,
            subtract_function,
            division_function
            ]
        )
        
        self.config = types.GenerateContentConfig(
           tools=[self.tool]
        )
        self.model="gemini-flash-latest"

        self.memory = Memory()

        user_memory = self.memory.load_memory()
        
        print("MEMORY:", user_memory)

        self.system_prompt = f"""
        You are BK, a helpful AI agent

        User information:
        {user_memory}


        Explain concepts in simple tamil mixed English.
        Keep answers short.

        If user asks programming questions,
        explain step by step.
        """
        self.chat_history= [
            f"system: {self.system_prompt}"
        ]
        

    def run(self, user_input):
        self.chat_history.append(
            f"User: {user_input}"

        )

        while True:

           response= self.client.models.generate_content(
           
               
            model=self.model,
            contents="\n".join(self.chat_history),
            config=self.config
        )
           part = response.candidates[0].content.parts[0]

           if not part.function_call:
               self.chat_history.append(
                 f"Gemini: {response.text}"

               )
               self.extractor.extract(user_input)

           
               return response.text

           function_name= part.function_call.name

           a= part.function_call.args["a"]
           b= part.function_call.args["b"]

           result = execute_tool(
                     function_name,
                     a,
                     b
           )

           function_response= types.Part.from_function_response(
                     name=function_name,
                     response={
                        "result":result
                    }
           )
           final_response = self.client.models.generate_content(
                     model=self.model,
                     contents=[
                        user_input,
                        part,
                        function_response
                     ]
           )
           self.chat_history.append(
                f"Gemini: {final_response.text}"
           )
           self.extractor.extract(user_input)

           return response.text


           return final_response.text 
           