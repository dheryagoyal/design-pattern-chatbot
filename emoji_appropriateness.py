
from dataclasses import dataclass

import emoji


@dataclass
class EmojiDecision:

    appropriate: bool
    selected_emoji: str
    reason: str


class EmojiAppropriatenessEngine:

    def __init__(self):

        self.emotion_emojis = {

            "happiness": "😊",
            "relief": "🎉",
            "celebration": "🎉",
            "amusement": "😂",
            "gratitude": "😊",
            "affection": "😊",
            "appreciation": "😊",
            "approval": "👍",
            "confidence": "👍",
            "excitement": "🎉"

        }

    def decide(
        self,
        context,
        personality,
        category="ordinary"
    ):

        personality = personality.lower().strip()

        # Structured responses do not need emojis.
        if category != "ordinary":

            return EmojiDecision(
                False,
                "",
                "Structured response category."
            )

        # Formal personality prohibits emojis.
        if personality == "formal":

            return EmojiDecision(
                False,
                "",
                "Formal personality prohibits emojis."
            )

        if personality != "informal":

            return EmojiDecision(
                False,
                "",
                "Unknown personality."
            )

        # Serious conversations take priority.
        if context.serious_context:

            return EmojiDecision(
                False,
                "",
                "Serious context requires sensitivity."
            )

        # Avoid emojis when sarcasm is suspected.
        if context.sarcasm_detected:

            return EmojiDecision(
                False,
                "",
                "Possible sarcasm or frustration."
            )

        # Avoid inappropriate emotional reactions.
        if context.final_sentiment in [

            "negative",
            "mixed",
            "uncertain",
            "neutral"

        ]:

            return EmojiDecision(
                False,
                "",
                "Sentiment does not support emoji usage."
            )

        # Select an emoji based on emotion.
        selected = self.emotion_emojis.get(
            context.emotion,
            ""
        )

        if not selected:

            return EmojiDecision(
                False,
                "",
                "No suitable emoji for this emotion."
            )

        return EmojiDecision(
            True,
            selected,
            "Emoji matches the detected emotion."
        )

    def apply(self, response, decision):

        # Remove existing emojis before making
        # the final contextual emoji decision.
        clean_response = emoji.replace_emoji(
            response,
            replace=""
        ).strip()

        if not decision.appropriate:

            return clean_response

        if not decision.selected_emoji:

            return clean_response

        return (
            clean_response
            + " "
            + decision.selected_emoji
        )
