
from dataclasses import dataclass

import emoji

from vaderSentiment.vaderSentiment import (
    SentimentIntensityAnalyzer
)


@dataclass
class SentimentResult:

    original_text: str
    clean_text: str

    positive: float
    negative: float
    neutral: float
    compound: float

    sentiment: str
    intensity: str

    detected_emojis: list[str]


class SentimentEngine:

    def __init__(self):

        self.analyzer = SentimentIntensityAnalyzer()

    def extract_emojis(self, text):

        return [
            item["emoji"]
            for item in emoji.emoji_list(text)
        ]

    def remove_emojis(self, text):

        return emoji.replace_emoji(
            text,
            replace=" "
        ).strip()

    def classify_sentiment(self, compound):

        if compound >= 0.05:
            return "positive"

        elif compound <= -0.05:
            return "negative"

        return "neutral"

    def classify_intensity(self, compound):

        score = abs(compound)

        if score < 0.05:
            return "none"

        elif score < 0.30:
            return "mild"

        elif score < 0.70:
            return "moderate"

        return "strong"

    def analyze(self, text):

        detected_emojis = self.extract_emojis(text)

        clean_text = self.remove_emojis(text)

        scores = self.analyzer.polarity_scores(
            clean_text
        )

        compound = scores["compound"]

        sentiment = self.classify_sentiment(
            compound
        )

        intensity = self.classify_intensity(
            compound
        )

        return SentimentResult(

            original_text=text,

            clean_text=clean_text,

            positive=scores["pos"],

            negative=scores["neg"],

            neutral=scores["neu"],

            compound=compound,

            sentiment=sentiment,

            intensity=intensity,

            detected_emojis=detected_emojis

        )
