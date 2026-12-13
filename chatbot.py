
from factory import ResponseFactory
from logger import Logger
from responses import responses
from memory import ConversationMemory
from strategy import FormalStrategy, InformalStrategy
from skill_engine import ToneFormattingSkill


class Chatbot:
    def __init__(self, strategy):
        self.factory = ResponseFactory()
        self.logger = Logger()
        self.strategy = strategy
        self.invalid_count = 0
        self.memory = ConversationMemory()
        self.skill = ToneFormattingSkill()
        self.last_skill_result = None

    def set_strategy(self, strategy):
        self.strategy = strategy
        self.invalid_count = 0

    def get_personality(self):
        if isinstance(self.strategy, FormalStrategy):
            return "formal"

        if isinstance(self.strategy, InformalStrategy):
            return "informal"

        raise ValueError("Unsupported personality strategy.")

    def apply_skill(self, response, category="ordinary"):
        result = self.skill.apply(
            response,
            personality=self.get_personality(),
            category=category
        )

        self.last_skill_result = result

        if self.skill.config["validation"].get(
            "log_violations", True
        ):
            if result.initial_validation.violations:
                self.logger.log(
                    "[Skill] Detected violations: "
                    + "; ".join(
                        result.initial_validation.violations
                    )
                )

            if result.corrections:
                self.logger.log(
                    "[Skill] Corrections: "
                    + "; ".join(result.corrections)
                )

            if not result.final_validation.compliant:
                self.logger.log(
                    "[Skill] Unresolved violations: "
                    + "; ".join(
                        result.final_validation.violations
                    )
                )

        return result.response

    def get_available_options(self):
        options = list(responses.keys())

        options.extend([
            "switch to formal",
            "switch to informal",
            "history",
            "what did i say last"
        ])

        return self.skill.format_options(options)

    def get_response(self, user_input):
        user_input = user_input.lower().strip()
        category = "ordinary"

        if user_input == "history":
            self.invalid_count = 0
            category = "history"

            response = self.skill.format_history(
                self.memory.get_history()
            )

        elif user_input == "what did i say last":
            self.invalid_count = 0
            category = "last_message"

            response = self.skill.format_last_message(
                self.memory.get_last_message()
            )

        elif user_input == "switch to formal":
            self.set_strategy(FormalStrategy())
            response = "Switched to formal personality."

        elif user_input == "switch to informal":
            self.set_strategy(InformalStrategy())
            response = "Switched to informal personality."

        elif user_input in responses:
            self.invalid_count = 0

            response = self.strategy.respond(user_input)

            if user_input == "help":
                category = "help"

        else:
            handler = self.factory.create_handler()
            response = handler.get_response(user_input)

            self.invalid_count += 1

            if self.invalid_count >= 2:
                response += (
                    "\n\n" + self.get_available_options()
                )
                category = "options"

        # Apply the skill before delivering or storing
        # the generated response.
        response = self.apply_skill(response, category)

        self.logger.log("User: " + user_input)
        self.logger.log("Bot: " + response)

        # Preserve the original memory behaviour.
        excluded_commands = [
            "history",
            "what did i say last",
            "switch to formal",
            "switch to informal",
            "bye"
        ]

        if user_input not in excluded_commands:
            self.memory.add_message(user_input, response)

        return response
