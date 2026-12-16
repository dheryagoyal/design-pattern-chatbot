
from emoji_context import EmojiContextEngine

from emoji_appropriateness import (
    EmojiAppropriatenessEngine
)

from sentiment_responses import (
    SentimentResponseEngine
)


context_engine = EmojiContextEngine()

emoji_engine = EmojiAppropriatenessEngine()

response_engine = SentimentResponseEngine()


messages = [

    "I am extremely happy today!",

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

    "I finally succeeded 🎉",

    "asdjkhqwue",

    "I am having a terrible day.",

    "I got the job 😅"

]


for message in messages:

    context = context_engine.analyze(message)

    print("=" * 65)

    print("User:", message)

    print("Sentiment:", context.final_sentiment)

    print("Emotion:", context.emotion)

    for personality in ["formal", "informal"]:

        response = response_engine.get_response(
            context,
            personality
        )

        if response is None:

            print(
                personality.capitalize() + ":",
                "[Use existing chatbot response]"
            )

            continue

        decision = emoji_engine.decide(
            context,
            personality
        )

        final_response = emoji_engine.apply(
            response,
            decision
        )

        print(
            personality.capitalize() + ":",
            final_response
        )
