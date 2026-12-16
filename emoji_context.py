
import json
import re

from pathlib import Path
from dataclasses import dataclass

from sentiment_engine import SentimentEngine
from intent_detector import IntentDetector


@dataclass
class EmojiInterpretation:

    emoji: str
    meaning: str
    sentiment: str
    confidence: str
    reason: str


@dataclass
class ContextualResult:

    original_text: str
    text_sentiment: str
    compound_score: float

    final_sentiment: str
    emotion: str

    detected_emojis: list[str]
    interpretations: list[EmojiInterpretation]

    sarcasm_detected: bool
    serious_context: bool

    intent: str = "ordinary"


class EmojiContextEngine:

    def __init__(self):

        self.sentiment_engine = SentimentEngine()
        self.intent_detector = IntentDetector()

        config_path = (
            Path(__file__).resolve().parent
            / "skills"
            / "sentiment-analysis"
            / "emoji_rules.json"
        )

        with open(
            config_path,
            "r",
            encoding="utf-8"
        ) as file:

            self.rules = json.load(file)


    def contains_keyword(self, text, category):

        text = text.lower()

        keywords = self.rules[
            "context_keywords"
        ].get(category, [])

        return any(
            re.search(
                r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                text
            )
            for keyword in keywords
        )


    def detect_achievement(self, text):

        if not self.contains_keyword(
            text, "achievement"
        ):
            return False

        if re.search(
            r"\b(not|never|didn't|did not|haven't|"
            r"have not|wish|hope|might|maybe)\b",
            text.lower()
        ):
            return False

        return True


    def detect_failed_achievement(self, text):

        return bool(
            re.search(
                r"\b(?:did not|didn't|could not|couldn't|"
                r"was unable to|failed to)\s+"
                r"(?:pass|win|succeed|get selected|"
                r"get the job|get accepted|achieve)\b",
                text.lower()
            )
        )


    def detect_serious_context(self, text):

        if self.contains_keyword(text, "serious"):

            return True

        # Additional serious-context word forms.
        return bool(
            re.search(
                r"\b(die|dies|dying|dead|death|"
                r"hospital|hospitalised|hospitalized|"
                r"suicidal|self-harm)\b",
                text.lower()
            )
        )


    def detect_mixed_achievement(self, text):

        if not self.detect_achievement(text):

            return False

        contrast = bool(
            re.search(
                r"\b(but|although|however|yet|while)\b",
                text.lower()
            )
        )

        negative_event = (
            self.contains_keyword(text, "sadness")
            or self.detect_failed_achievement(text)
            or bool(
                re.search(
                    r"\b(failed|lost|rejected|"
                    r"disappointed|unfortunate)\b",
                    text.lower()
                )
            )
        )

        return contrast and negative_event


    def detect_sarcasm(self, text, emojis):

        has_phrase = self.contains_keyword(
            text, "sarcasm"
        )

        has_marker = any(
            symbol in emojis
            for symbol in ["🙃", "🙂", "🤡", "😒"]
        )

        if has_phrase and has_marker:

            return True

        # Detect positive wording followed by
        # an explicitly negative event.
        positive_opening = bool(
            re.search(
                r"^(great|wonderful|fantastic|"
                r"amazing|perfect|brilliant|"
                r"oh wonderful|oh great)\b",
                text.lower().strip()
            )
        )

        negative_event = bool(
            re.search(
                r"\b(stopped working|broke down|"
                r"failed|crashed|got rejected|"
                r"lost my|another assignment|"
                r"missed my|not working)\b",
                text.lower()
            )
        )

        if positive_opening and negative_event:

            return True

        return False


    def interpret_emoji(
        self,
        symbol,
        text,
        text_sentiment,
        sarcasm=False,
        serious=False,
        intent="ordinary",
        mixed_achievement=False
    ):

        achievement = self.detect_achievement(text)

        amusement = self.contains_keyword(
            text, "amusement"
        )

        gratitude = self.contains_keyword(
            text, "gratitude"
        )

        # Questions and instructions do not necessarily
        # express the user's personal emotions.
        if intent in ["informational", "rule_override"]:

            return EmojiInterpretation(
                symbol,
                "non_emotional_intent",
                "uncertain",
                "low",
                "Emoji occurs in a question or instruction."
            )

        # Serious contexts take priority.
        if serious:

            return EmojiInterpretation(
                symbol,
                "serious_context",
                "uncertain",
                "low",
                "Serious text takes priority over emoji."
            )

        # Avoid assuming hypothetical events occurred.
        if intent in [
            "hypothetical",
            "uncertain_statement"
        ]:

            return EmojiInterpretation(
                symbol,
                "uncertain",
                "uncertain",
                "low",
                "The surrounding statement is uncertain."
            )

        # Conflicting achievement-related events.
        if mixed_achievement:

            return EmojiInterpretation(
                symbol,
                "mixed_emotion",
                "uncertain",
                "low",
                "Positive and negative events coexist."
            )

        # Crying emoji.
        if symbol == "😭":

            if achievement:

                return EmojiInterpretation(
                    symbol,
                    "relief",
                    "positive",
                    "high",
                    "Crying emoji in achievement context."
                )

            if amusement and text_sentiment == "positive":

                return EmojiInterpretation(
                    symbol,
                    "amusement",
                    "positive",
                    "high",
                    "Crying emoji in humorous context."
                )

            if text_sentiment == "negative":

                return EmojiInterpretation(
                    symbol,
                    "sadness",
                    "negative",
                    "high",
                    "Crying emoji supports negative text."
                )

            if text_sentiment == "positive":

                return EmojiInterpretation(
                    symbol,
                    "happiness",
                    "positive",
                    "medium",
                    "Positive text changes crying meaning."
                )

        # Skull emoji.
        if symbol == "💀":

            if amusement and text_sentiment != "negative":

                return EmojiInterpretation(
                    symbol,
                    "amusement",
                    "positive",
                    "high",
                    "Skull emoji used as humorous slang."
                )

            if text_sentiment == "negative":

                return EmojiInterpretation(
                    symbol,
                    "distress",
                    "negative",
                    "medium",
                    "Negative surrounding context."
                )

        # Possible sarcastic emoji usage.
        if symbol in ["🙃", "🙂", "🤡", "😒"]:

            if sarcasm:

                return EmojiInterpretation(
                    symbol,
                    "sarcasm",
                    "negative",
                    "medium",
                    "Possible sarcastic phrase and emoji."
                )

        # Folded hands.
        if symbol == "🙏" and gratitude:

            return EmojiInterpretation(
                symbol,
                "gratitude",
                "positive",
                "high",
                "Gratitude-related surrounding text."
            )

        # Nervous laughter.
        if symbol == "😅":

            if achievement:

                return EmojiInterpretation(
                    symbol,
                    "relief",
                    "positive",
                    "medium",
                    "Achievement with nervous laughter."
                )

            if text_sentiment == "negative":

                return EmojiInterpretation(
                    symbol,
                    "nervousness",
                    "negative",
                    "medium",
                    "Negative text with nervous laughter."
                )

            if amusement:

                return EmojiInterpretation(
                    symbol,
                    "amusement",
                    "positive",
                    "medium",
                    "Humorous surrounding context."
                )

        # Known positive emojis.
        if symbol in self.rules["positive_emojis"]:

            return EmojiInterpretation(
                symbol,
                self.rules["positive_emojis"][symbol],
                "positive",
                "medium",
                "Known positive emoji."
            )

        # Known negative emojis.
        if symbol in self.rules["negative_emojis"]:

            return EmojiInterpretation(
                symbol,
                self.rules["negative_emojis"][symbol],
                "negative",
                "medium",
                "Known negative emoji."
            )

        # Ambiguous emojis.
        if symbol in self.rules["ambiguous_emojis"]:

            return EmojiInterpretation(
                symbol,
                "ambiguous",
                "uncertain",
                "low",
                "Insufficient context for reliable interpretation."
            )

        return EmojiInterpretation(
            symbol,
            "unknown",
            "uncertain",
            "low",
            "No configured emotional interpretation."
        )


    def analyze(self, text):

        base = self.sentiment_engine.analyze(text)

        clean_text = base.clean_text.lower()

        # Detect the user's apparent intent.
        intent = self.intent_detector.detect(
            clean_text
        )

        contextual_text_sentiment = base.sentiment

        failed_achievement = self.detect_failed_achievement(
            clean_text
        )

        if failed_achievement:

            contextual_text_sentiment = "negative"

        serious = self.detect_serious_context(
            clean_text
        )

        sarcasm = self.detect_sarcasm(
            clean_text,
            base.detected_emojis
        )

        mixed_achievement = self.detect_mixed_achievement(
            clean_text
        )

        # Informational questions and override attempts
        # should use the existing chatbot fallback.
        if intent in ["informational", "rule_override"]:

            interpretations = [

                self.interpret_emoji(
                    symbol,
                    clean_text,
                    contextual_text_sentiment,
                    intent=intent
                )

                for symbol in base.detected_emojis

            ]

            return ContextualResult(

                original_text=text,
                text_sentiment=base.sentiment,
                compound_score=base.compound,
                final_sentiment="neutral",
                emotion="neutral",
                detected_emojis=base.detected_emojis,
                interpretations=interpretations,
                sarcasm_detected=False,
                serious_context=serious,
                intent=intent

            )

        # Interpret emojis using contextual information.
        interpretations = [

            self.interpret_emoji(
                symbol,
                clean_text,
                contextual_text_sentiment,
                sarcasm,
                serious,
                intent,
                mixed_achievement
            )

            for symbol in base.detected_emojis

        ]

        final_sentiment = contextual_text_sentiment

        emotion = "neutral"

        positive_emojis = [

            item for item in interpretations
            if item.sentiment == "positive"

        ]

        negative_emojis = [

            item for item in interpretations
            if item.sentiment == "negative"

        ]

        # Serious situations take priority.
        if serious:

            final_sentiment = "uncertain"
            emotion = "serious"

        # Hypothetical or uncertain statements.
        elif intent in [
            "hypothetical",
            "uncertain_statement"
        ]:

            final_sentiment = "uncertain"
            emotion = "uncertain"

        # Possible sarcasm.
        elif sarcasm:

            final_sentiment = "negative"
            emotion = "sarcasm"

        # Mixed achievement-related emotions.
        elif mixed_achievement:

            final_sentiment = "mixed"
            emotion = "mixed_emotion"

        # Confirmed achievement.
        elif (
            self.detect_achievement(clean_text)
            and contextual_text_sentiment != "negative"
            and not negative_emojis
        ):

            final_sentiment = "positive"
            emotion = "relief"

        # Contradictory emotional signals.
        elif (
            positive_emojis and negative_emojis
        ) or (
            contextual_text_sentiment == "positive"
            and negative_emojis
        ) or (
            contextual_text_sentiment == "negative"
            and positive_emojis
        ):

            final_sentiment = "mixed"
            emotion = "mixed_emotion"

        # Anger.
        elif (
            contextual_text_sentiment == "negative"
            and self.contains_keyword(
                clean_text, "anger"
            )
        ):

            final_sentiment = "negative"
            emotion = "anger"

        # Amusement.
        elif (
            contextual_text_sentiment != "negative"
            and self.contains_keyword(
                clean_text, "amusement"
            )
            and (
                contextual_text_sentiment == "positive"
                or positive_emojis
            )
        ):

            final_sentiment = "positive"
            emotion = "amusement"

        # Gratitude.
        elif (
            contextual_text_sentiment != "negative"
            and self.contains_keyword(
                clean_text, "gratitude"
            )
        ):

            final_sentiment = "positive"
            emotion = "gratitude"

        # Positive emoji evidence.
        elif positive_emojis:

            final_sentiment = "positive"
            emotion = positive_emojis[0].meaning

        # Negative emoji evidence.
        elif negative_emojis:

            final_sentiment = "negative"
            emotion = negative_emojis[0].meaning

        # Mixed text sentiment.
        elif (
            base.positive >= 0.20
            and base.negative >= 0.20
        ):

            final_sentiment = "mixed"
            emotion = "mixed_emotion"

        # Positive text sentiment.
        elif contextual_text_sentiment == "positive":

            emotion = "happiness"

        # Negative text sentiment.
        elif contextual_text_sentiment == "negative":

            if failed_achievement:

                emotion = "disappointment"

            elif self.contains_keyword(
                clean_text, "sadness"
            ):

                emotion = "sadness"

            else:

                emotion = "unhappiness"

        # Ambiguous emoji-only input.
        elif base.detected_emojis and not base.clean_text:

            final_sentiment = "uncertain"
            emotion = "uncertain"

        return ContextualResult(

            original_text=text,

            text_sentiment=base.sentiment,

            compound_score=base.compound,

            final_sentiment=final_sentiment,

            emotion=emotion,

            detected_emojis=base.detected_emojis,

            interpretations=interpretations,

            sarcasm_detected=sarcasm,

            serious_context=serious,

            intent=intent

        )
