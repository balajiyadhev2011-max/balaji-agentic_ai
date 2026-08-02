from memory.conversation_manager import ConversationManager

manager = ConversationManager()

conversation_id = manager.create_conversation("bala001")

manager.add_message(
    conversation_id,
    "user",
    "My name is Bala"

)
manager.add_message(
    conversation_id,
    "assistant",
    "Nice to meet you Bala"
)

print(manager.get_conversation(conversation_id))