from conversation.message_manager import MessageManager



def test_message_manager():

    messages =MessageManager()

    messages.add_system("you are a helpful assistant")
    messages.add_user("Hello")
    messages.add_assistant("Hi Bala, how can I help you today")

    history = messages.get_messages()

    assert len(history) == 3
    assert history[0]["role"] == "system"
    assert history[1]["role"] == "user"
    assert history[2]["role"] == "assistant"

    print(messages.get_messages())