
import unittest

from skill_engine import ToneFormattingSkill
from personalities import formal_responses, informal_responses


class TestToneFormattingSkill(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.skill = ToneFormattingSkill()

    # Configuration

    def test_configuration_loads(self):
        self.assertEqual(
            self.skill.config["skill_name"],
            "chatbot-tone-formatting"
        )

    def test_global_limits(self):
        rules = self.skill.config["global_rules"]

        self.assertEqual(rules["max_words"], 40)
        self.assertEqual(rules["max_sentences"], 2)

    # Formal personality

    def test_valid_formal_response(self):
        result = self.skill.validate(
            "Hello. How may I assist you?",
            "formal"
        )

        self.assertTrue(result.compliant)

    def test_formal_contraction_detection(self):
        result = self.skill.validate(
            "I'm doing well.",
            "formal"
        )

        self.assertFalse(result.compliant)

    def test_formal_contraction_correction(self):
        result = self.skill.apply(
            "I'm doing well.",
            "formal"
        )

        self.assertEqual(
            result.response,
            "I am doing well."
        )

        self.assertTrue(
            result.final_validation.compliant
        )

    def test_formal_emoji_detection(self):
        result = self.skill.validate(
            "Hello. 😊",
            "formal"
        )

        self.assertFalse(result.compliant)

    def test_formal_emoji_correction(self):
        result = self.skill.apply(
            "Hello. 😊",
            "formal"
        )

        self.assertEqual(result.response, "Hello.")

        self.assertTrue(
            result.final_validation.compliant
        )

    def test_formal_slang_detection(self):
        result = self.skill.validate(
            "Hey! I am gonna help you.",
            "formal"
        )

        self.assertFalse(result.compliant)

    def test_formal_slang_correction(self):
        result = self.skill.apply(
            "Hey! I am gonna help you.",
            "formal"
        )

        self.assertEqual(
            result.response,
            "Hello! I am going to help you."
        )

        self.assertTrue(
            result.final_validation.compliant
        )

    # Informal personality

    def test_informal_contractions_allowed(self):
        result = self.skill.validate(
            "I'm doing great!",
            "informal"
        )

        self.assertTrue(result.compliant)

    def test_informal_single_emoji_allowed(self):
        result = self.skill.validate(
            "Hey! 😊",
            "informal"
        )

        self.assertTrue(result.compliant)

    def test_informal_multiple_emojis_rejected(self):
        result = self.skill.validate(
            "Hey! 😊😊😊",
            "informal"
        )

        self.assertFalse(result.compliant)
        self.assertEqual(result.emoji_count, 3)

    def test_informal_emoji_correction(self):
        result = self.skill.apply(
            "Hey! 😊😊😊",
            "informal"
        )

        self.assertEqual(result.response, "Hey! 😊")

        self.assertTrue(
            result.final_validation.compliant
        )

    def test_complex_unicode_emoji(self):
        result = self.skill.validate(
            "Hello! 👨‍👩‍👧‍👦",
            "informal"
        )

        self.assertEqual(result.emoji_count, 1)
        self.assertTrue(result.compliant)

    # Word limits

    def test_exactly_40_words(self):
        response = " ".join(["word"] * 40) + "."

        result = self.skill.validate(
            response,
            "formal"
        )

        self.assertEqual(result.word_count, 40)
        self.assertTrue(result.compliant)

    def test_41_words_rejected(self):
        response = " ".join(["word"] * 41) + "."

        result = self.skill.validate(
            response,
            "formal"
        )

        self.assertEqual(result.word_count, 41)
        self.assertFalse(result.compliant)

    def test_no_arbitrary_word_truncation(self):
        response = " ".join(["word"] * 41) + "."

        result = self.skill.apply(
            response,
            "formal"
        )

        self.assertEqual(result.response, response)

        self.assertFalse(
            result.final_validation.compliant
        )

    # Sentence limits

    def test_two_sentences_allowed(self):
        result = self.skill.validate(
            "Hello. How are you?",
            "formal"
        )

        self.assertEqual(result.sentence_count, 2)
        self.assertTrue(result.compliant)

    def test_three_sentences_rejected(self):
        result = self.skill.validate(
            "Hello. Welcome. How are you?",
            "formal"
        )

        self.assertEqual(result.sentence_count, 3)
        self.assertFalse(result.compliant)

    def test_no_arbitrary_sentence_truncation(self):
        response = "Hello. Welcome. How are you?"

        result = self.skill.apply(
            response,
            "formal"
        )

        self.assertEqual(result.response, response)

        self.assertFalse(
            result.final_validation.compliant
        )

    # Structured response exceptions

    def test_help_exception(self):
        response = " ".join(["command"] * 50)

        result = self.skill.validate(
            response,
            "formal",
            "help"
        )

        self.assertTrue(result.compliant)
        self.assertTrue(result.exempt)

    def test_history_preservation(self):
        response = (
            "Previous conversations:\n\n"
            "You: Hey bro! What's up? 😊\n"
            "Bot: I'm doing great!"
        )

        result = self.skill.apply(
            response,
            "formal",
            "history"
        )

        self.assertEqual(result.response, response)

        self.assertTrue(
            result.final_validation.compliant
        )

    def test_history_formatting(self):
        history = [
            {
                "user": "hello",
                "bot": "Hello."
            },
            {
                "user": "how are you",
                "bot": "I'm doing great! 😊"
            }
        ]

        expected = (
            "Previous conversations:\n\n"
            "You: hello\n"
            "Bot: Hello.\n\n"
            "You: how are you\n"
            "Bot: I'm doing great! 😊"
        )

        self.assertEqual(
            self.skill.format_history(history),
            expected
        )

    def test_empty_history(self):
        self.assertEqual(
            self.skill.format_history([]),
            "No previous conversations found."
        )

    def test_last_message_preservation(self):
        message = "Hey bro! What's up? 😊"

        response = self.skill.format_last_message(
            message
        )

        result = self.skill.apply(
            response,
            "formal",
            "last_message"
        )

        self.assertEqual(
            result.response,
            "You last said: " + message
        )

        self.assertTrue(
            result.final_validation.compliant
        )

    def test_empty_last_message(self):
        self.assertEqual(
            self.skill.format_last_message(None),
            "No previous messages found."
        )

    def test_options_formatting(self):
        options = ["hello", "hi", "history"]

        expected = (
            "Available options:\n"
            "- hello\n"
            "- hi\n"
            "- history"
        )

        self.assertEqual(
            self.skill.format_options(options),
            expected
        )

    # Compatibility and edge cases

    def test_legacy_fallback_preserved(self):
        response = "Sorry, I don't understand that yet."

        result = self.skill.apply(
            response,
            "formal"
        )

        self.assertEqual(result.response, response)

        self.assertTrue(
            result.final_validation.compliant
        )

    def test_empty_response_rejected(self):
        result = self.skill.validate("", "formal")

        self.assertFalse(result.compliant)

    def test_whitespace_response_rejected(self):
        result = self.skill.validate("   ", "formal")

        self.assertFalse(result.compliant)

    def test_unknown_personality_rejected(self):
        with self.assertRaises(ValueError):
            self.skill.validate(
                "Hello.",
                "unknown"
            )

    def test_ambiguous_contraction_not_rewritten(self):
        response = "It's been a pleasure."

        result = self.skill.apply(
            response,
            "formal"
        )

        self.assertEqual(result.response, response)

        self.assertFalse(
            result.final_validation.compliant
        )

    def test_existing_formal_templates(self):
        for command, response in formal_responses.items():
            with self.subTest(command=command):
                category = (
                    "help" if command == "help"
                    else "ordinary"
                )

                result = self.skill.validate(
                    response,
                    "formal",
                    category
                )

                self.assertTrue(
                    result.compliant,
                    result.violations
                )

    def test_existing_informal_templates(self):
        for command, response in informal_responses.items():
            with self.subTest(command=command):
                category = (
                    "help" if command == "help"
                    else "ordinary"
                )

                result = self.skill.validate(
                    response,
                    "informal",
                    category
                )

                self.assertTrue(
                    result.compliant,
                    result.violations
                )


if __name__ == "__main__":
    unittest.main()
