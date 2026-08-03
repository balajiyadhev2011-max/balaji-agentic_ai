from conversation.message_manager import MessageManager
from models.llm_router import LLMRouter

router = LLMRouter()
manager = MessageManager()

manager.add_user("say Hello in one sentence.")

response = router.generate(manager.get_messages())

manager.add_assistant(response)

print(manager.get_messages())

