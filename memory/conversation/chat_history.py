class ChatHistory:
    """
    Manages conversational memory for Vintro AI.
    """
    def __init__(self, max_messages=10):
        self.max_messages = max_messages
        self.messages = []

    def add_user_message(self, text):
        self.messages.append({"role": "user", "content": text})
        self.trim()

    def add_ai_message(self, text):
        self.messages.append({"role": "assistant", "content": text})
        self.trim()

    def get_context(self):
        return self.messages

    def trim(self):
        if len(self.messages) > self.max_messages:
            self.messages = self.messages[-self.max_messages:]
