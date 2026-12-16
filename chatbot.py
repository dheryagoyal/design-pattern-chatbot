
from factory import ResponseFactory
from logger import Logger
from responses import responses
from memory import ConversationMemory
from strategy import FormalStrategy, InformalStrategy
from skill_engine import ToneFormattingSkill

from emoji_context import EmojiContextEngine
from emoji_appropriateness import EmojiAppropriatenessEngine
from sentiment_responses import SentimentResponseEngine


class Chatbot:

    def __init__(self, strategy):

        # Existing chatbot components.
        self.factory = ResponseFactory()
        self.logger = Logger()
        self.strategy = strategy
        self.invalid_count = 0
        self.memory = ConversationMemory()

        # Tone and formatting skill.
        self.skill = ToneFormattingSkill()
        self.last_skill_result = None

        # Sentiment analysis components.
        self.context_engine = EmojiContextEngine()

        self.emoji_engine = EmojiAppropriatenessEngine()

        self.sentiment_response_engine = (
            SentimentResponseEngine()
        )

        # Store latest sentiment analysis results.
        self.last_sentiment_result = None
        self.last_emoji_decision = None


    def set_strategy(self, strategy):

        self.strategy = strategy
        self.invalid_count = 0


    def get_personality(self):

        if isinstance(self.strategy, FormalStrategy):

            return "formal"

        if isinstance(self.strategy, InformalStrategy):

            return "informal"

        raise ValueError(
            "Unsupported personality strategy."
        )


    def apply_skill(
        self,
        response,
        category="ordinary"
    ):

        result = self.skill.apply(
            response,
            personality=self.get_personality(),
            category=category
        )

        self.last_skill_result = result

        if self.skill.config["validation"].get(
            "log_violations",
            True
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


    def analyze_sentiment(self, user_input):

        context = self.context_engine.analyze(
            user_input
        )

        self.last_sentiment_result = context

        self.logger.log(
            "[Sentiment] Text sentiment: "
            + context.text_sentiment
        )

        self.logger.log(
            "[Sentiment] VADER score: "
            + str(context.compound_score)
        )

        self.logger.log(
            "[Sentiment] Final sentiment: "
            + context.final_sentiment
        )

        self.logger.log(
            "[Sentiment] Emotion: "
            + context.emotion
        )

        self.logger.log(
            "[Sentiment] Sarcasm detected: "
            + str(context.sarcasm_detected)
        )

        self.logger.log(
            "[Sentiment] Serious context: "
            + str(context.serious_context)
        )

        for interpretation in context.interpretations:

            self.logger.log(
                "[Emoji Context] "
                + interpretation.emoji
                + " -> "
                + interpretation.meaning
                + " | Confidence: "
                + interpretation.confidence
            )

        return context


    def get_sentiment_response(self, context):

        personality = self.get_personality()

        response = (
            self.sentiment_response_engine.get_response(
                context,
                personality
            )
        )

        # Neutral messages use the original chatbot.
        if response is None:

            return None

        decision = self.emoji_engine.decide(
            context,
            personality,
            category="ordinary"
        )

        self.last_emoji_decision = decision

        self.logger.log(
            "[Emoji Decision] Appropriate: "
            + str(decision.appropriate)
        )

        self.logger.log(
            "[Emoji Decision] Selected emoji: "
            + (decision.selected_emoji or "None")
        )

        self.logger.log(
            "[Emoji Decision] Reason: "
            + decision.reason
        )

        response = self.emoji_engine.apply(
            response,
            decision
        )

        return response


    def get_response(self, user_input):

        # Preserve capitalization, punctuation and emojis
        # for sentiment analysis.
        original_input = user_input.strip()

        # Normalize input for existing command matching.
        user_input = original_input.lower()

        category = "ordinary"

        # Reset analysis information for each new message.
        self.last_sentiment_result = None
        self.last_emoji_decision = None

        # Handle history command.
        if user_input == "history":

            self.invalid_count = 0

            category = "history"

            response = self.skill.format_history(
                self.memory.get_history()
            )

        # Handle last-message command.
        elif user_input == "what did i say last":

            self.invalid_count = 0

            category = "last_message"

            response = self.skill.format_last_message(
                self.memory.get_last_message()
            )

        # Handle personality switching.
        elif user_input == "switch to formal":

            self.set_strategy(FormalStrategy())

            response = "Switched to formal personality."

        elif user_input == "switch to informal":

            self.set_strategy(InformalStrategy())

            response = "Switched to informal personality."

        # Preserve all existing predefined responses.
        elif user_input in responses:

            self.invalid_count = 0

            response = self.strategy.respond(
                user_input
            )

            if user_input == "help":

                category = "help"

        # Analyze messages outside predefined responses.
        else:

            context = self.analyze_sentiment(
                original_input
            )

            sentiment_response = (
                self.get_sentiment_response(context)
            )

            # Recognized emotional message.
            if sentiment_response is not None:

                self.invalid_count = 0

                response = sentiment_response

            # Unsupported or neutral message.
            else:

                handler = self.factory.create_handler()

                response = handler.get_response(
                    user_input
                )

                self.invalid_count += 1

                # Display available options after
                # two consecutive unsupported messages.
                if self.invalid_count >= 2:

                    response += (
                        "\n\n"
                        + self.get_available_options()
                    )

                    category = "options"

        # Existing tone and formatting skill remains
        # the final response validation layer.
        response = self.apply_skill(
            response,
            category
        )

        # Log the original user message and final response.
        self.logger.log(
            "User: " + original_input
        )

        self.logger.log(
            "Bot: " + response
        )

        # Commands that should not enter conversation memory.
        excluded_commands = [

            "history",

            "what did i say last",

            "switch to formal",

            "switch to informal",

            "bye"

        ]

        if user_input not in excluded_commands:

            self.memory.add_message(
                original_input,
                response
            )

        return response
