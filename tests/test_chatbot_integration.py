
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from chatbot import Chatbot
from strategy import FormalStrategy, InformalStrategy
from memory import ConversationMemory
from responses import responses


class TestChatbotIntegration(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.memory = ConversationMemory()

        # Preserve the user's real conversation history.
        self.original_path = self.memory.file_path
        self.original_history = self.memory.history

        self.addCleanup(self.restore_memory)

        self.memory.file_path = (
            Path(self.temp_dir.name) / "history.json"
        )

        self.memory.history = []

        # Prevent tests from modifying the real log file.
        self.logger_patch = patch(
            "chatbot.Logger.log"
        )

        self.mock_logger = self.logger_patch.start()
        self.addCleanup(self.logger_patch.stop)

        self.bot = Chatbot(FormalStrategy())

    def restore_memory(self):
        self.memory.file_path = self.original_path
        self.memory.history = self.original_history

    def test_formal_response(self):
        response = self.bot.get_response("hello")

        self.assertEqual(
            response,
            "Hello. How may I assist you?"
        )

        self.assertTrue(
            self.bot.last_skill_result
            .final_validation.compliant
        )

    def test_informal_response(self):
        self.bot.set_strategy(InformalStrategy())

        response = self.bot.get_response("how are you")

        self.assertEqual(
            response,
            "I'm doing great! How about you?"
        )

        self.assertTrue(
            self.bot.last_skill_result
            .final_validation.compliant
        )

    def test_skill_correction_integration(self):
        with patch.object(
            self.bot.strategy,
            "respond",
            return_value="Hey! I'm gonna help you."
        ):
            response = self.bot.get_response("hello")

        self.assertEqual(
            response,
            "Hello! I am going to help you."
        )

        self.assertFalse(
            self.bot.last_skill_result
            .initial_validation.compliant
        )

        self.assertTrue(
            self.bot.last_skill_result
            .final_validation.compliant
        )

    def test_corrected_response_saved(self):
        with patch.object(
            self.bot.strategy,
            "respond",
            return_value="I'm doing well."
        ):
            self.bot.get_response("hello")

        history = self.memory.get_history()

        self.assertEqual(
            history[-1]["bot"],
            "I am doing well."
        )

    def test_first_invalid_input(self):
        response = self.bot.get_response("abcdef")

        self.assertEqual(
            response,
            "Sorry, I don't understand that yet."
        )

        self.assertEqual(self.bot.invalid_count, 1)

        self.assertNotIn(
            "Available options:",
            response
        )

    def test_second_invalid_input(self):
        self.bot.get_response("abcdef")

        response = self.bot.get_response("xyzabc")

        self.assertEqual(self.bot.invalid_count, 2)

        self.assertIn(
            "Available options:",
            response
        )

        self.assertTrue(
            self.bot.last_skill_result
            .final_validation.exempt
        )

    def test_options_contain_supported_commands(self):
        menu = self.bot.get_available_options()

        for command in responses:
            self.assertIn("- " + command, menu)

        for command in [
            "switch to formal",
            "switch to informal",
            "history",
            "what did i say last"
        ]:
            self.assertIn("- " + command, menu)

    def test_invalid_counter_reset(self):
        self.bot.get_response("abcdef")
        self.bot.get_response("hello")

        self.assertEqual(self.bot.invalid_count, 0)

        response = self.bot.get_response("xyzabc")

        self.assertNotIn(
            "Available options:",
            response
        )

    def test_switch_to_informal(self):
        response = self.bot.get_response(
            "switch to informal"
        )

        self.assertEqual(
            response,
            "Switched to informal personality."
        )

        self.assertEqual(
            self.bot.get_personality(),
            "informal"
        )

    def test_switch_to_formal(self):
        self.bot.set_strategy(InformalStrategy())

        self.bot.get_response("switch to formal")

        self.assertEqual(
            self.bot.get_personality(),
            "formal"
        )

    def test_switch_resets_invalid_counter(self):
        self.bot.get_response("abcdef")

        self.bot.get_response("switch to informal")

        self.assertEqual(self.bot.invalid_count, 0)

    def test_empty_history(self):
        response = self.bot.get_response("history")

        self.assertEqual(
            response,
            "No previous conversations found."
        )

    def test_history_preserves_personality(self):
        self.bot.set_strategy(InformalStrategy())

        original = self.bot.get_response("how are you")

        self.bot.set_strategy(FormalStrategy())

        history = self.bot.get_response("history")

        self.assertIn(original, history)

    def test_history_command_not_stored(self):
        self.bot.get_response("hello")

        count_before = len(self.memory.history)

        self.bot.get_response("history")

        self.assertEqual(
            len(self.memory.history),
            count_before
        )

    def test_last_message(self):
        self.bot.get_response("hello")

        response = self.bot.get_response(
            "what did i say last"
        )

        self.assertEqual(
            response,
            "You last said: hello"
        )

    def test_empty_last_message(self):
        response = self.bot.get_response(
            "what did i say last"
        )

        self.assertEqual(
            response,
            "No previous messages found."
        )

    def test_persistent_memory_reload(self):
        self.bot.get_response("hello")

        self.assertTrue(
            self.memory.file_path.exists()
        )

        self.memory.history = []
        self.memory.load_history()

        self.assertEqual(
            self.memory.get_last_message(),
            "hello"
        )

    def test_help_exception(self):
        self.bot.get_response("help")

        self.assertTrue(
            self.bot.last_skill_result
            .final_validation.exempt
        )

    def test_goodbye_processed_by_skill(self):
        response = self.bot.get_response("bye")

        self.assertEqual(
            response,
            "Goodbye. Have a wonderful day."
        )

        self.assertTrue(
            self.bot.last_skill_result
            .final_validation.compliant
        )

    def test_unresolved_violations_logged(self):
        with patch.object(
            self.bot.strategy,
            "respond",
            return_value="Hello. Welcome. How are you?"
        ):
            response = self.bot.get_response("hello")

        self.assertEqual(
            response,
            "Hello. Welcome. How are you?"
        )

        self.assertFalse(
            self.bot.last_skill_result
            .final_validation.compliant
        )

        messages = [
            call.args[0]
            for call in self.mock_logger.call_args_list
        ]

        self.assertTrue(
            any(
                "[Skill] Unresolved violations:" in msg
                for msg in messages
            )
        )


if __name__ == "__main__":
    unittest.main()
