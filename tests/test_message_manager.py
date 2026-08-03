from conversation.message_manager import MessageManager

messages =MessageManager()

messages.add_system("you are a helpful assistant")
messages.add_user("Hello")
messages.add_assistant("Hi Bala, how can I help you today")

print(messages.get_messages())