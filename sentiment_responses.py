
class SentimentResponseEngine:

    def __init__(self):

        self.responses = {

            "formal": {

                "happiness":
                    "I am pleased to hear that.",

                "relief":
                    "Congratulations on your achievement. "
                    "That is wonderful news.",

                "celebration":
                    "Congratulations. That is a wonderful achievement.",

                "amusement":
                    "I am glad you found that amusing.",

                "gratitude":
                    "You are most welcome.",

                "affection":
                    "I appreciate your kind words.",

                "appreciation":
                    "Thank you for your appreciation.",

                "approval":
                    "I am pleased that you approve.",

                "confidence":
                    "It is good to hear that you feel confident.",

                "excitement":
                    "That sounds very exciting.",

                "sadness":
                    "I am sorry to hear that. "
                    "Would you like to talk about it?",

                "disappointment":
                    "I am sorry things did not go as expected. "
                    "Would you like to discuss it?",

                "unhappiness":
                    "I am sorry to hear that. "
                    "Is there anything you would like to discuss?",

                "anger":
                    "That sounds upsetting. "
                    "Would you like to explain what happened?",

                "frustration":
                    "That sounds frustrating. "
                    "Would you like to discuss the situation?",

                "annoyance":
                    "That sounds unpleasant. "
                    "What happened?",

                "sarcasm":
                    "It sounds as though the situation may be frustrating. "
                    "Would you like to discuss it?",

                "heartbreak":
                    "I am sorry you are experiencing this. "
                    "Would you like to talk about it?",

                "anxiety":
                    "That sounds concerning. "
                    "Would you like to discuss what is troubling you?",

                "fear":
                    "That sounds frightening. "
                    "Would you like to explain what happened?",

                "worry":
                    "I understand that you may be concerned. "
                    "Would you like to discuss it?",

                "exhaustion":
                    "That sounds exhausting. "
                    "I hope you have an opportunity to rest.",

                "nervousness":
                    "It sounds as though you may be nervous. "
                    "Would you like to talk about it?",

                "distress":
                    "I am sorry you are experiencing this. "
                    "Would you like to explain further?",

                "mixed_emotion":
                    "It sounds as though you have mixed feelings. "
                    "Would you like to explain further?",

                "serious":
                    "That sounds like a serious situation. "
                    "Would you like to tell me more?",

                "uncertain":
                    "I am uncertain how to interpret that. "
                    "Could you please elaborate?"

            },

            "informal": {

                "happiness":
                    "That's great to hear!",

                "relief":
                    "That's amazing! Congratulations!",

                "celebration":
                    "That's awesome! Congratulations!",

                "amusement":
                    "Glad you found that funny!",

                "gratitude":
                    "You're welcome!",

                "affection":
                    "That's really sweet of you!",

                "appreciation":
                    "Thanks! I really appreciate that.",

                "approval":
                    "Glad you liked it!",

                "confidence":
                    "That's great! Keep it up!",

                "excitement":
                    "That sounds exciting!",

                "sadness":
                    "I'm sorry to hear that. "
                    "Want to talk about it?",

                "disappointment":
                    "That's disappointing. "
                    "Want to talk about what happened?",

                "unhappiness":
                    "Sorry you're feeling that way. "
                    "Want to talk about it?",

                "anger":
                    "That sounds upsetting. "
                    "What happened?",

                "frustration":
                    "That sounds frustrating. "
                    "Want to talk about it?",

                "annoyance":
                    "That sounds annoying. "
                    "What happened?",

                "sarcasm":
                    "Sounds like that might be frustrating. "
                    "What's going on?",

                "heartbreak":
                    "I'm really sorry you're going through that. "
                    "Want to talk about it?",

                "anxiety":
                    "That sounds stressful. "
                    "What's worrying you?",

                "fear":
                    "That sounds scary. "
                    "Want to tell me what happened?",

                "worry":
                    "Sounds like something is bothering you. "
                    "Want to talk about it?",

                "exhaustion":
                    "That sounds exhausting. "
                    "Hope you get some rest.",

                "nervousness":
                    "Sounds like you might be nervous. "
                    "What's going on?",

                "distress":
                    "I'm sorry you're dealing with that. "
                    "Want to tell me more?",

                "mixed_emotion":
                    "Sounds like you've got mixed feelings. "
                    "Want to talk about it?",

                "serious":
                    "That sounds serious. "
                    "Want to tell me more?",

                "uncertain":
                    "I'm not quite sure what you mean. "
                    "Could you tell me more?"

            }

        }

    def get_response(self, context, personality):

        personality = personality.lower().strip()

        if personality not in self.responses:

            raise ValueError(
                "Unsupported personality."
            )

        # Neutral input should use the existing chatbot.
        if context.final_sentiment == "neutral":

            return None

        # Handle serious contexts before other emotions.
        if context.serious_context:

            return self.responses[personality]["serious"]

        personality_responses = self.responses[
            personality
        ]

        # Select an emotion-specific response.
        response = personality_responses.get(
            context.emotion
        )

        if response is not None:

            return response

        # Fallback based on overall sentiment.
        fallback_emotions = {

            "positive": "happiness",

            "negative": "unhappiness",

            "mixed": "mixed_emotion",

            "uncertain": "uncertain"

        }

        fallback = fallback_emotions.get(
            context.final_sentiment
        )

        if fallback is None:

            return None

        return personality_responses.get(
            fallback
        )
