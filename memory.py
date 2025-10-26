class SimpleMemory:
    def __init__(self):
        self.conversation_history = []

    def add_message(self, role, content):
        self.conversation_history.append({"role": role, "content": content})

    def get_history(self):
        return self.conversation_history

    def get_recent_history(self, num=10):
        return self.conversation_history[-num:]
