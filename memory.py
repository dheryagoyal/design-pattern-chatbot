import json
from pathlib import Path


class ConversationMemory:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.file_path = Path(__file__).parent / "history.json"
            cls._instance.history = []
            cls._instance.load_history()

        return cls._instance

    def load_history(self):
        if self.file_path.exists():
            with open(self.file_path, "r", encoding="utf-8") as file:
                self.history = json.load(file)

    def save_history(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(self.history, file, indent=4)

    def add_message(self, user_input, bot_response):
        self.history.append({
            "user": user_input,
            "bot": bot_response
        })

        self.save_history()

    def get_history(self, limit=5):
        return self.history[-limit:]

    def get_last_message(self):
        if self.history:
            return self.history[-1]["user"]

        return None