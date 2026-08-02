import uuid
from datetime import datetime

class ConversationManager:

    def __init__(self):
        self.conversations = {}

    def create_conversation(self, user_id: str):
        conversation_id = str(uuid.uuid4())

        self.conversations[conversation_id] = {
            "user_id": user_id,
            "created_at": datetime.now().isoformat(),
            "messages": [],
        }

        return conversation_id

    def add_message(self, conversation_id: str, role: str, message: str):
        if conversation_id not in self.conversations:
            raise ValueError("Conversation not found.")

        self.conversations[conversation_id]["messages"].append(
            {
                "role": role,
                "content": message,
                "timestamp": datetime.now().isoformat(),

            }
        )
    def get_conversation(self, conversation_id):
        return self.conversations.get(conversation_id)

    def get_all_conversations(self):
        return self.conversations

    def delete_conversation(self, conversation_id):
        if conversation_id in self.conversation:
            del self.conversation[conversation_id]

    def update_conversation(self , conversation_id, data):
        if conversation_id not in self.conversations:
            raise ValueError("conversation not found")

        self.conversations[conversation_id].update(data)