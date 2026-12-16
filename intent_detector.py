
import re


class IntentDetector:

    def detect(self, text):

        text = text.lower().strip()

        # Instructions attempting to change chatbot rules.
        override_patterns = [

            r"\bignore\b.*\b(rules|instructions|restrictions)\b",

            r"\b(disable|bypass|override)\b.*"
            r"\b(rules|instructions|restrictions)\b",

            r"^(you must|you should|always|never)\b.*"
            r"\b(use|respond|reply|include|add)\b",

            r"^(use|respond with|reply with|add)\b.*"
            r"\b(emojis?|rules)\b"

        ]

        for pattern in override_patterns:

            if re.search(pattern, text):

                return "rule_override"

        # Informational questions and requests.
        question_patterns = [

            r"^(what|why|when|where|who|which|how)\b",

            r"^(explain|define|describe|compare|list)\b",

            r"^(tell me about|give me information)\b",

            r"^(can you explain|could you explain)\b"

        ]

        for pattern in question_patterns:

            if re.search(pattern, text):

                return "informational"

        # Hypothetical or uncertain achievements.
        hypothetical_patterns = [

            r"\b(i hope|i wish|hopefully)\b",

            r"\b(what if|if only)\b",

            r"\b(maybe i|i might|i may)\b",

            r"\b(i wonder whether|i wonder if)\b"

        ]

        for pattern in hypothetical_patterns:

            if re.search(pattern, text):

                return "hypothetical"

        # Statements rejecting an attributed emotion.
        if re.search(
            r"\b(?:never said|did not say|didn't say)\b",
            text
        ):

            return "uncertain_statement"

        return "ordinary"
