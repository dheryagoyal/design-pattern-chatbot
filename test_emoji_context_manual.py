
from emoji_context import EmojiContextEngine


engine = EmojiContextEngine()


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

    "I AM SO HAPPY!!!",

    "Thank you so much 🙏",

    "I got the job 😅",

    "My friend passed away 😭",

    "I am sad but also happy 😊😢",

    "😭",

    "💀",

    "I did not pass my exams 😭",

    "The weather is normal.",

    "I am having a terrible day 😊",

    "I hate this 😡",

    "I finally succeeded 🎉"

]


for message in messages:

    result = engine.analyze(message)

    print("=" * 65)

    print("Original:", result.original_text)

    print("Text sentiment:", result.text_sentiment)

    print("VADER score:", result.compound_score)

    print("Final sentiment:", result.final_sentiment)

    print("Emotion:", result.emotion)

    print("Sarcasm:", result.sarcasm_detected)

    print("Serious context:", result.serious_context)

    print("Emojis:", result.detected_emojis)

    for item in result.interpretations:

        print("  Emoji:", item.emoji)

        print("  Meaning:", item.meaning)

        print("  Sentiment:", item.sentiment)

        print("  Confidence:", item.confidence)

        print("  Reason:", item.reason)
