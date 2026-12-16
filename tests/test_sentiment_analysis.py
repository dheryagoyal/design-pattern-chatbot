
import unittest
import emoji

from sentiment_engine import SentimentEngine
from emoji_context import EmojiContextEngine
from emoji_appropriateness import EmojiAppropriatenessEngine
from sentiment_responses import SentimentResponseEngine


class TestSentimentEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.engine = SentimentEngine()

    def test_positive(self):
        result = self.engine.analyze("I am extremely happy!")
        self.assertEqual(result.sentiment, "positive")

    def test_negative(self):
        result = self.engine.analyze("I am having a terrible day.")
        self.assertEqual(result.sentiment, "negative")

    def test_neutral(self):
        result = self.engine.analyze("The book is on the table.")
        self.assertEqual(result.sentiment, "neutral")

    def test_negation(self):
        result = self.engine.analyze("I am not happy")
        self.assertEqual(result.sentiment, "negative")

    def test_emoji_extraction(self):
        result = self.engine.analyze("Hello 😊🎉")
        self.assertEqual(result.detected_emojis, ["😊", "🎉"])

    def test_emoji_removal(self):
        result = self.engine.analyze("Hello 😊")
        self.assertEqual(result.clean_text, "Hello")

    def test_strong_sentiment(self):
        result = self.engine.analyze("I AM SO HAPPY!!!")
        self.assertEqual(result.intensity, "strong")

    def test_empty_input(self):
        result = self.engine.analyze("")
        self.assertEqual(result.sentiment, "neutral")


class TestContextualEmojiEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.engine = EmojiContextEngine()

    def test_crying_positive(self):
        result = self.engine.analyze("I passed my exams 😭")
        self.assertEqual(result.final_sentiment, "positive")
        self.assertEqual(result.emotion, "relief")

    def test_crying_negative(self):
        result = self.engine.analyze("I failed my exams 😭")
        self.assertEqual(result.final_sentiment, "negative")
        self.assertEqual(result.emotion, "sadness")

    def test_skull_amusement(self):
        result = self.engine.analyze("That joke was hilarious 💀")
        self.assertEqual(result.emotion, "amusement")

    def test_sarcasm(self):
        result = self.engine.analyze("Great, another assignment 🙃")
        self.assertTrue(result.sarcasm_detected)
        self.assertEqual(result.final_sentiment, "negative")

    def test_serious_context(self):
        result = self.engine.analyze("My friend passed away 😭")
        self.assertTrue(result.serious_context)
        self.assertEqual(result.emotion, "serious")

    def test_gratitude(self):
        result = self.engine.analyze("Thank you so much 🙏")
        self.assertEqual(result.emotion, "gratitude")

    def test_anger(self):
        result = self.engine.analyze("I am really angry 😡")
        self.assertEqual(result.emotion, "anger")

    def test_mixed_emotions(self):
        result = self.engine.analyze("I am sad but also happy 😊😢")
        self.assertEqual(result.final_sentiment, "mixed")

    def test_positive_emoji_only(self):
        result = self.engine.analyze("😊")
        self.assertEqual(result.final_sentiment, "positive")

    def test_ambiguous_emoji_only(self):
        result = self.engine.analyze("😭")
        self.assertEqual(result.final_sentiment, "uncertain")

    def test_skull_without_context(self):
        result = self.engine.analyze("💀")
        self.assertEqual(result.final_sentiment, "uncertain")

    def test_failed_achievement(self):
        result = self.engine.analyze("I did not pass my exams 😭")
        self.assertEqual(result.final_sentiment, "negative")
        self.assertEqual(result.emotion, "sadness")

    def test_original_vader_preserved(self):
        result = self.engine.analyze("I passed my exams 😭")
        self.assertEqual(result.text_sentiment, "neutral")
        self.assertEqual(result.final_sentiment, "positive")

    def test_contradictory_emoji(self):
        result = self.engine.analyze("I am having a terrible day 😊")
        self.assertEqual(result.final_sentiment, "mixed")

    def test_gibberish(self):
        result = self.engine.analyze("asdjkhqwue")
        self.assertEqual(result.final_sentiment, "neutral")


class TestEmojiAppropriateness(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.context_engine = EmojiContextEngine()
        cls.emoji_engine = EmojiAppropriatenessEngine()

    def decide(self, message, personality="informal",
               category="ordinary"):

        context = self.context_engine.analyze(message)

        return self.emoji_engine.decide(
            context,
            personality,
            category
        )

    def test_formal_no_emoji(self):
        decision = self.decide("I passed my exams 😭", "formal")
        self.assertFalse(decision.appropriate)
        self.assertEqual(decision.selected_emoji, "")

    def test_informal_celebration(self):
        decision = self.decide("I passed my exams 😭")
        self.assertTrue(decision.appropriate)
        self.assertEqual(decision.selected_emoji, "🎉")

    def test_negative_no_emoji(self):
        decision = self.decide("I failed my exams 😭")
        self.assertFalse(decision.appropriate)

    def test_serious_no_emoji(self):
        decision = self.decide("My friend passed away 😭")
        self.assertFalse(decision.appropriate)

    def test_sarcasm_no_emoji(self):
        decision = self.decide("Great, another assignment 🙃")
        self.assertFalse(decision.appropriate)

    def test_mixed_no_emoji(self):
        decision = self.decide("I am sad but also happy 😊😢")
        self.assertFalse(decision.appropriate)

    def test_neutral_no_emoji(self):
        decision = self.decide("The book is on the table.")
        self.assertFalse(decision.appropriate)

    def test_uncertain_no_emoji(self):
        decision = self.decide("😭")
        self.assertFalse(decision.appropriate)

    def test_amusement_emoji(self):
        decision = self.decide("That joke was hilarious 💀")
        self.assertEqual(decision.selected_emoji, "😂")

    def test_gratitude_emoji(self):
        decision = self.decide("Thank you so much 🙏")
        self.assertEqual(decision.selected_emoji, "😊")

    def test_structured_response_no_emoji(self):
        decision = self.decide(
            "I am happy 😊",
            category="history"
        )
        self.assertFalse(decision.appropriate)

    def test_unknown_personality(self):
        decision = self.decide("I am happy 😊", "unknown")
        self.assertFalse(decision.appropriate)

    def test_single_emoji_limit(self):
        decision = self.decide("I passed my exams 😭")

        response = self.emoji_engine.apply(
            "Congratulations! 😊😊😊",
            decision
        )

        self.assertEqual(emoji.emoji_count(response), 1)

    def test_remove_inappropriate_emoji(self):
        decision = self.decide("I failed my exams 😭")

        response = self.emoji_engine.apply(
            "I am sorry to hear that. 😂",
            decision
        )

        self.assertEqual(emoji.emoji_count(response), 0)


class TestSentimentResponses(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.context_engine = EmojiContextEngine()
        cls.response_engine = SentimentResponseEngine()

    def get_response(self, message, personality):

        context = self.context_engine.analyze(message)

        return self.response_engine.get_response(
            context,
            personality
        )

    def test_formal_positive_response(self):
        response = self.get_response(
            "I passed my exams 😭",
            "formal"
        )
        self.assertIn("Congratulations", response)

    def test_informal_positive_response(self):
        response = self.get_response(
            "I passed my exams 😭",
            "informal"
        )
        self.assertIn("Congratulations", response)

    def test_negative_response(self):
        response = self.get_response(
            "I failed my exams 😭",
            "formal"
        )
        self.assertIn("sorry", response.lower())

    def test_neutral_fallback(self):
        response = self.get_response(
            "The book is on the table.",
            "formal"
        )
        self.assertIsNone(response)

    def test_gibberish_fallback(self):
        response = self.get_response(
            "asdjkhqwue",
            "informal"
        )
        self.assertIsNone(response)

    def test_personality_difference(self):
        formal = self.get_response(
            "I am happy",
            "formal"
        )

        informal = self.get_response(
            "I am happy",
            "informal"
        )

        self.assertNotEqual(formal, informal)

    def test_templates_contain_no_emojis(self):
        for personality in self.response_engine.responses.values():
            for response in personality.values():
                self.assertEqual(
                    emoji.emoji_count(response),
                    0
                )

    def test_invalid_personality(self):
        with self.assertRaises(ValueError):
            self.get_response("I am happy", "unknown")


if __name__ == "__main__":
    unittest.main()
