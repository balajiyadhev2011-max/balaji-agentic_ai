
from memory.memory import Memory
from memory.extractor import MemoryExtractor
from models.llm_router import LLMRouter
from planning.planner import Planner
from execution.executor import Executor
from routing.intent_router import IntentRouter
import json
from memory.conversation_manager import ConversationManager
from execution.context_manager import ContextManager


class Agent:

    def __init__(self):

        
        self.conversation_manager = ConversationManager()
        
        self.conversation_id = self.conversation_manager.create_conversation("bala001")
        
        self.intent_router = IntentRouter()
        
        self.router = LLMRouter()
        
        print("Agent Router:", id(self.router))
        
        self.planner = Planner(self.router)
        
        self.context_manager = ContextManager()

        self.executor = Executor(
             self.context_manager,
             self.router
)
        

        self.extractor = MemoryExtractor(self.router)
        

        
        self.memory = Memory()
        

        user_memory = self.memory.load_memory()

        self.system_prompt = f"""
You are BK, a helpful AI assistant.

User information:
{user_memory}

Use the tool results to answer accurately.

Rules:
- Never invent information.
- Reply naturally.
- If user asks in English, reply in English.
- If user asks in Tamil, reply in Tamil mixed with English.
"""

    def build_answer_prompt(
            self,
            user_input,
            tool_result
    ):
        

         return f"""
{self.system_prompt}

User asked:
{user_input}

Verified information from executed tools:
{tool_result}

Rules:
- Use only the verified tool information.
- Never invent information.
- Never mention tools, planner, executor or JSON.
- If a tool returns a generated file, do NOT regenerate its contents.
- Simply tell the user the file was created successfully and mention the file path.

Language:
- English question -> English answer only.
- Tamil question -> Tamil mixed with English.

Answer:
"""
        


    def run(self, user_input):
        
        self.conversation_manager.add_message(
            self.conversation_id,
            "user",
            user_input
        )

        intent = self.intent_router.route(user_input)

        print("Intent:", intent)

        plan= self.planner.create_plan(
            user_input,
            intent
            )

        print("GENERATED PLAN:")
        print(json.dumps(plan, indent=2))

        result= self.executor.execute(plan)
        
        print(result)
        


        successful_results = [
            step
            for step in result
            if step["success"]
]

        tool_result = json.dumps(
            successful_results,
            indent=2
)
    
        
        prompt= self.build_answer_prompt(
            user_input,
            tool_result
)
    

        response = self.router.generate(prompt)
        self.conversation_manager.add_message(
            self.conversation_id,
            "assistant",
            response
        )
        
        self.extractor.extract(user_input)
        return response.strip()
    
       