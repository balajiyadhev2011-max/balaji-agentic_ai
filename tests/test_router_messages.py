from conversation.message_manager import MessageManager
from models.router_provider import get_router


def test_router_with_messages():

    router = get_router()
    manager = MessageManager()

    manager.add_user(
        "say Hello in one sentence."
    )

    response = router.generate(
        manager.get_messages()
    )

    manager.add_assistant(response)

    history = manager.get_messages()

    assert len(history) == 2
    assert history[0]["role"] == "user"
    assert history[1]["role"] == "assistant"
    assert response is not None