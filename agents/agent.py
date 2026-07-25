from google import genai

from memory.memory import Memory
from memory.extractor import MemoryExtractor
from planning.planner import Planner
from execution.executor import Executor
import os
from dotenv import load_dotenv


load_dotenv()

class Agent:

    def __init__(self):
        self.planner = Planner()
        self.executor = Executor()

        self.extractor = MemoryExtractor()

        self.client = genai.Client(api_key=os.getenv("Gemini_API_KEY"))
        # self.tool = types.Tool(
        #     function_declarations=[
        #         multiply_function,
        #         add_function,
        #         subtract_function,
        #         division_function,
        #         rag_function,
        #     ]
        # )

        # self.config = types.GenerateContentConfig(tools=[self.tool])
        self.model = "gemini-flash-latest"

        self.memory = Memory()

        user_memory = self.memory.load_memory()

        self.system_prompt = f"""
You are BK, a helpful AI agent

User information:
{user_memory}

Explain concepts in simple tamil mixed English.
Keep answers short.

If user asks programming questions,
explain step by step.
"""
        self.chat_history = [f"system: {self.system_prompt}"]

    def run(self, user_input):
        self.chat_history.append(f"User: {user_input}")
        plan= self.planner.create_plan(user_input)

        print("Generated Plan:")
        print(plan)
#         clean_plan = (
#             plan.replace("```json", "")
#                 .replace("```", "")
#                 .strip()
# )


#         parsed_plan =json.loads(clean_plan)
        result= self.executor.execute(plan)

        self.extractor.extract(user_input)

        prompt=f"""
        {self.system_prompt}


        User request:
        {user_input}

        Tool result:
        {result}

        Answer the user's request naturally.
        Do not mention tools or execution unless necessary.
        Keep the response short.

        """

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt

        )

        self.extractor.extract(user_input)
        return response.text

        # while True:

        #     response = self.client.models.generate_content(
        #         model=self.model,
        #         contents="\n".join(self.chat_history),
        #         config=self.config,
        #     )
        #     part = response.candidates[0].content.parts[0]

        #     if not part.function_call:
        #         self.chat_history.append(f"Gemini: {response.text}")
        #         self.extractor.extract(user_input)

        #         return response.text

        #     function_name = part.function_call.name

        #     args = dict(part.function_call.args)

        #     result = execute_tool(function_name, **args)

        #     function_response = types.Part.from_function_response(
        #         name=function_name, response={"result": result}
        #     )
        #     final_response = self.client.models.generate_content(
        #         model=self.model, contents=[user_input, part, function_response]
        #     )
        #     self.chat_history.append(f"Gemini: {final_response.text}")
        #     self.extractor.extract(user_input)

        #     return final_response.text
