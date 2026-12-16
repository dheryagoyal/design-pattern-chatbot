
from emoji_context import EmojiContextEngine

from emoji_appropriateness import (
    EmojiAppropriatenessEngine
)


context_engine = EmojiContextEngine()

emoji_engine = EmojiAppropriatenessEngine()


messages = [

    "I passed my exams 😭",

    "I failed my exams 😭",

    "That joke was hilarious 💀",

    "Great, another assignment 🙃",

    "My friend passed away 😭",

    "Thank you so much 🙏",

    "I am really angry 😡",

    "I love this! ❤️",

    "😊",

    "😭",

    "I am sad but also happy 😊😢",

    "The book is on the table.",

    "I did not pass my exams 😭",

    "I finally succeeded 🎉"

]


for message in messages:

    context = context_engine.analyze(message)

    print("=" * 65)

    print("User:", message)

    print("Sentiment:", context.final_sentiment)

    print("Emotion:", context.emotion)

    for personality in ["formal", "informal"]:

        decision = emoji_engine.decide(
            context,
            personality
        )

        print()

        print("Personality:", personality)

        print(
            "Emoji appropriate:",
            decision.appropriate
        )

        print(
            "Selected emoji:",
            decision.selected_emoji or "None"
        )

        print("Reason:", decision.reason)
