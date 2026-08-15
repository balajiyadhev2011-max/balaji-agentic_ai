
from memory.memory import Memory
from memory.extractor import MemoryExtractor
from planning.planner import Planner
from execution.executor import Executor
from routing.intent_router import IntentRouter
import json
from memory.conversation_manager import ConversationManager
from execution.context_manager import ContextManager
from conversation.message_manager import MessageManager
from models.router_provider import get_router
import re


class Agent:

    def __init__(self):

        
        self.conversation_manager = ConversationManager()

        self.router = get_router()
        
        self.conversation_id = self.conversation_manager.create_conversation("bala001")
        
        self.intent_router = IntentRouter()

        self.message_manager = MessageManager()
        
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
- Use user information only when the user's question is related to that information.
- For greetings such as "hello", "hi", or "hey", respond naturally with a short greeting.
- Do not proactively mention the user's profile, experience, skills, or background unless the user asks about them.
"""
    def build_messages(
            self,
            user_input,
            tool_result
    ): 
        self.message_manager.clear()
        
        self.message_manager = MessageManager()

        self.message_manager.add_system(
            self.system_prompt
        
        )

        self.message_manager.add_system(

        f"""

Verified information from executed tools:
{tool_result}

Rules:
- Use only the verified tool information.
- Never invent information.
- Never mention tools, planner, executor or JSON.


FILE OUTPUT RULE:

- If tool_result contains a file path, return that EXACT file path.
- Never invent a file path.
- Never create a path such as /Users/BK/Desktop/test_data.json.
- Never change the file path.
- Never generate a fake filename.

If no file path is present in tool_result, do NOT claim that a file was created.

- Do NOT summarize file contents.
- Do NOT explain bug details.
- Do NOT repeat description, success message, or report information.
- Do NOT regenerate the file content.

Language:
- English question -> English answer only.
- Tamil question -> Tamil mixed with English.

Answer:
"""     
        )
        
        self.message_manager.add_user(user_input)

        return self.message_manager.get_messages()

        
    def run(self, user_input, background_tasks=None):

    # 1. Store user input in execution context
        self.context_manager.set(
            "user_input",
            user_input
    )

    # 2. Conversation
        self.conversation_manager.add_message(
            self.conversation_id,
            "user",
            user_input
    )

    # 3. Detect intent
        intent = self.intent_router.route(user_input)

        print("Intent:", intent)

    # 4. Create plan
        plan = self.planner.create_plan(
            user_input,
            intent
    )

        print("GENERATED PLAN:")
        print(json.dumps(plan, indent=2))

    # 5. No tool required
        if not plan:

            messages = [
                {
                    "role": "system",
                    "content": self.system_prompt
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ]

            response = self.router.generate(messages)

            self.conversation_manager.add_message(
                self.conversation_id,
                "assistant",
                response
            )

            return response.strip()

    # 6. Execute plan
        print("ABOUT TO EXECUTE PLAN")

        result = self.executor.execute(plan)

        print("EXECUTION COMPLETED")
        print(result)

    # 7. Keep successful tool results
        # 7. Keep execution results
        tool_result = json.dumps(
            result,
            indent=2
        )
       # 8. Check generated file
        file_match = re.search(
            r"outputs[\\/][^\s\"']+\.xlsx",
            tool_result
        )

        if file_match:
            response = f"File created successfully: {file_match.group(0)}"
        else:
            # Normal AI response
            messages = self.build_messages(
                user_input,
                tool_result
            )

            response = self.router.generate(messages)

        # 9. Save assistant response
        self.conversation_manager.add_message(
            self.conversation_id,
            "assistant",
            response
        )

        # 10. Background memory extraction
        if background_tasks:
            background_tasks.add_task(
                self.extractor.extract,
                user_input
            )

        return response.strip()