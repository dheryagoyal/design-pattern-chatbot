
from sentiment_engine import SentimentEngine


engine = SentimentEngine()

messages = [

    "I am extremely happy today!",

    "I am having a terrible day.",

    "The book is on the table.",

    "I passed my exams 😭",

    "I failed my exams 😭",

    "That joke was hilarious 💀",

    "Great, another assignment 🙃",

    "I love this! ❤️",

    "I am really angry 😡",

    "😊",

    "I am not happy",

    "I AM SO HAPPY!!!"

]


for message in messages:

    result = engine.analyze(message)

    print("=" * 55)

    print("Original:", result.original_text)

    print("Clean text:", result.clean_text)

    print("Sentiment:", result.sentiment)

    print("Intensity:", result.intensity)

    print("Compound score:", result.compound)

    print("Positive:", result.positive)

    print("Negative:", result.negative)

    print("Neutral:", result.neutral)

    print("Detected emojis:", result.detected_emojis)
