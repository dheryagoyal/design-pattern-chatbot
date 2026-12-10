from factory import ResponseFactory
from logger import Logger
from config import Config
from responses import responses
from memory import ConversationMemory


class Chatbot:
    def __init__(self, strategy):
        self.factory = ResponseFactory()
        self.logger = Logger()
        self.strategy = strategy
        self.invalid_count = 0
        self.memory = ConversationMemory()

    def set_strategy(self, strategy):
        self.strategy = strategy
        self.invalid_count = 0

    def get_available_options(self):
        options = list(responses.keys())

        options.extend([
            "switch to formal",
            "switch to informal",
            "history",
            "what did i say last"
        ])

        menu = "\nAvailable options:\n"

        for option in options:
            menu += "- " + option + "\n"

        return menu

    def get_response(self, user_input):
        user_input = user_input.lower().strip()

        if user_input == "history":
            self.invalid_count = 0
            history = self.memory.get_history()

            if not history:
                response = "No previous conversations found."
            else:
                response = "Previous conversations:\n"

                for entry in history:
                    response += f"You: {entry['user']}\n"
                    response += f"Bot: {entry['bot']}\n"

        elif user_input == "what did i say last":
            self.invalid_count = 0
            last_message = self.memory.get_last_message()

            if last_message is None:
                response = "No previous messages found."
            else:
                response = f"You last said: {last_message}"

        elif user_input in responses:
            self.invalid_count = 0
            response = self.strategy.respond(user_input)

        else:
            handler = self.factory.create_handler()
            response = handler.get_response(user_input)

            self.invalid_count += 1

            if self.invalid_count >= 2:
                response += "\n" + self.get_available_options()

        self.logger.log("User: " + user_input)
        self.logger.log("Bot: " + response)

        if user_input not in ["history", "what did i say last"]:
            self.memory.add_message(user_input, response)

        return response