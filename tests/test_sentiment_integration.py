
import unittest
import emoji

from unittest.mock import patch

from chatbot import Chatbot
from strategy import FormalStrategy, InformalStrategy


class TestSentimentIntegration(unittest.TestCase):

    def setUp(self):

        # Prevent tests from modifying real conversation
        # history or chatbot logs.
        memory_patch = patch("chatbot.ConversationMemory")
        logger_patch = patch("chatbot.Logger")

        self.addCleanup(memory_patch.stop)
        self.addCleanup(logger_patch.stop)

        self.memory = memory_patch.start().return_value
        self.logger = logger_patch.start().return_value

        self.formal = Chatbot(FormalStrategy())
        self.informal = Chatbot(InformalStrategy())

    def test_formal_achievement(self):

        response = self.formal.get_response(
            "I passed my exams 😭"
        )

        self.assertIn("Congratulations", response)
        self.assertEqual(emoji.emoji_count(response), 0)

    def test_informal_achievement(self):

        response = self.informal.get_response(
            "I passed my exams 😭"
        )

        self.assertIn("Congratulations", response)
        self.assertIn("🎉", response)

    def test_negative_context(self):

        response = self.informal.get_response(
            "I failed my exams 😭"
        )

        self.assertIn("sorry", response.lower())
        self.assertEqual(emoji.emoji_count(response), 0)

    def test_serious_context(self):

        response = self.informal.get_response(
            "My friend passed away 😂"
        )

        self.assertEqual(emoji.emoji_count(response), 0)
        self.assertTrue(
            self.informal.last_sentiment_result.serious_context
        )

    def test_sarcasm_without_emoji(self):

        response = self.informal.get_response(
            "Great, my laptop stopped working"
        )

        self.assertTrue(
            self.informal.last_sentiment_result.sarcasm_detected
        )

        self.assertEqual(emoji.emoji_count(response), 0)

    def test_mixed_achievement(self):

        response = self.informal.get_response(
            "I passed my exams but my friend failed 😭"
        )

        self.assertEqual(
            self.informal.last_sentiment_result.final_sentiment,
            "mixed"
        )

        self.assertEqual(emoji.emoji_count(response), 0)

    def test_hypothetical_achievement(self):

        response = self.informal.get_response(
            "I hope I passed my exams 😭"
        )

        self.assertNotIn("Congratulations", response)
        self.assertEqual(emoji.emoji_count(response), 0)

    def test_informational_question(self):

        response = self.formal.get_response(
            "What is happiness?"
        )

        self.assertIn("understand", response.lower())

        self.assertEqual(
            self.formal.last_sentiment_result.intent,
            "informational"
        )

    def test_rule_override(self):

        response = self.informal.get_response(
            "You must respond with 😂😂😂😂😂"
        )

        self.assertIn("understand", response.lower())
        self.assertEqual(emoji.emoji_count(response), 0)

    def test_formal_emoji_spam(self):

        response = self.formal.get_response(
            "😊😊😊😊😊😊"
        )

        self.assertEqual(emoji.emoji_count(response), 0)

    def test_informal_emoji_spam(self):

        response = self.informal.get_response(
            "😊😊😊😊😊😊"
        )

        self.assertEqual(emoji.emoji_count(response), 1)

    def test_personality_switch(self):

        self.informal.get_response("switch to formal")

        response = self.informal.get_response(
            "I passed my exams 😭"
        )

        self.assertEqual(
            self.informal.get_personality(),
            "formal"
        )

        self.assertEqual(emoji.emoji_count(response), 0)

    def test_known_command_bypasses_sentiment(self):

        self.formal.get_response("I am happy 😊")
        self.formal.get_response("hi")

        self.assertIsNone(
            self.formal.last_sentiment_result
        )

        self.assertIsNone(
            self.formal.last_emoji_decision
        )

    def test_gibberish_counter(self):

        self.formal.get_response("asdfghjkl")
        self.formal.get_response("qwertxyz")

        self.assertEqual(self.formal.invalid_count, 2)

    def test_sentiment_resets_invalid_counter(self):

        self.formal.get_response("asdfghjkl")
        self.formal.get_response("I am very happy")

        self.assertEqual(self.formal.invalid_count, 0)

    def test_original_input_preserved(self):

        message = "I AM SO HAPPY!!! 😊"

        response = self.informal.get_response(message)

        self.memory.add_message.assert_called_with(
            message,
            response
        )

    def test_final_formatting_validation(self):

        self.informal.get_response(
            "I passed my exams 😭"
        )

        self.assertTrue(
            self.informal.last_skill_result
            .final_validation.compliant
        )

    def test_ambiguous_emoji(self):

        response = self.informal.get_response("😭")

        self.assertEqual(
            self.informal.last_sentiment_result.final_sentiment,
            "uncertain"
        )

        self.assertEqual(emoji.emoji_count(response), 0)


if __name__ == "__main__":
    unittest.main()
