class MessageManager:
    def __init__(self):
        self.messages =[]

    def add_message(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })
    
    def add_system(self, content):
        self.add_message(
            "system",
            content
        )

    def add_user(self, content):
        self.add_message(
            "user",
            content
        )

    def add_assistant(self, content):
        self.add_message(
            "assistant",
            content
        )
    def get_messages(self):
        return self.messages.copy()

    def get_last_message(self):
        if not self.messages:
            return None
        return self.messages[-1]

    def count(self):
        return len(self.messages)

    def clear(self):
        self.messages.clear()
    