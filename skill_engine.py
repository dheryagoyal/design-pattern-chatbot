
import json
import re
from pathlib import Path
from dataclasses import dataclass

import emoji


@dataclass
class ValidationResult:
    compliant: bool
    violations: list[str]
    word_count: int
    sentence_count: int
    emoji_count: int
    exempt: bool = False


@dataclass
class SkillResult:
    original_response: str
    response: str
    initial_validation: ValidationResult
    final_validation: ValidationResult
    corrections: list[str]


class ToneFormattingSkill:
    """
    Configuration-driven skill for validating and formatting
    chatbot responses.
    """

    def __init__(self, config_path=None):
        if config_path is None:
            config_path = (
                Path(__file__).resolve().parent
                / "skills"
                / "chatbot-tone-formatting"
                / "rules.json"
            )

        self.config_path = Path(config_path)
        self.config = self.load_config()

    def load_config(self):
        with self.config_path.open(
            "r", encoding="utf-8"
        ) as file:
            return json.load(file)

    @staticmethod
    def count_words(response):
        return len(response.split())
    @staticmethod
    def count_sentences(text):

        clean_text = emoji.replace_emoji(
            text,
            replace=" "
        ).strip()

        if not clean_text:
            return 0

        sentences = re.split(
            r"[.!?]+",
            clean_text
        )

        return sum(
            1 for sentence in sentences
            if sentence.strip()
        )
    @staticmethod
    def count_emojis(response):
        return emoji.emoji_count(response)

    @staticmethod
    def normalize_apostrophes(response):
        return response.replace("\u2019", "'")

    def find_contractions(self, response):
        normalized = self.normalize_apostrophes(
            response
        )

        pattern = (
            r"\b(?:[A-Za-z]+"
            r"(?:n't|'re|'ve|'ll|'d|'m)"
            r"|(?:it|that|what|who|where|when|"
            r"why|how|he|she|there|here|let)'s)\b"
        )

        return re.findall(
            pattern,
            normalized,
            flags=re.IGNORECASE
        )

    def find_slang(self, response):
        slang_words = self.config[
            "slang_replacements"
        ]

        found = []

        for word in slang_words:
            pattern = (
                r"\b" + re.escape(word) + r"\b"
            )

            if re.search(
                pattern,
                response,
                flags=re.IGNORECASE
            ):
                found.append(word)

        return found

    def is_exempt(self, category):
        categories = self.config[
            "structured_responses"
        ]["exempt_categories"]

        return category in categories

    def validate(
        self,
        response,
        personality="formal",
        category="ordinary"
    ):
        personality = personality.lower()

        if personality not in self.config[
            "personalities"
        ]:
            raise ValueError(
                f"Unsupported personality: {personality}"
            )

        word_count = self.count_words(response)
        sentence_count = self.count_sentences(response)
        emoji_count = self.count_emojis(response)

        violations = []

        if not self.config.get("enabled", True):
            return ValidationResult(
                True,
                [],
                word_count,
                sentence_count,
                emoji_count,
                True
            )

        global_rules = self.config["global_rules"]
        personality_rules = self.config[
            "personalities"
        ][personality]

        checks = self.config["validation"]

        if (
            not global_rules["allow_empty_response"]
            and not response.strip()
        ):
            violations.append(
                "Response must not be empty."
            )

        if self.is_exempt(category):
            return ValidationResult(
                not violations,
                violations,
                word_count,
                sentence_count,
                emoji_count,
                True
            )

        if checks.get("check_word_count", True):
            maximum = global_rules["max_words"]

            if word_count > maximum:
                violations.append(
                    f"Word count {word_count} "
                    f"exceeds maximum {maximum}."
                )

        if checks.get("check_sentence_count", True):
            maximum = global_rules["max_sentences"]

            if sentence_count > maximum:
                violations.append(
                    f"Sentence count {sentence_count} "
                    f"exceeds maximum {maximum}."
                )

        legacy_fallback = self.config[
            "exceptions"
        ]["legacy_fallback"]

        if (
            checks.get("check_contractions", True)
            and not personality_rules[
                "allow_contractions"
            ]
            and response != legacy_fallback
        ):
            contractions = self.find_contractions(
                response
            )

            if contractions:
                violations.append(
                    "Disallowed contractions: "
                    + ", ".join(contractions)
                )

        if checks.get("check_emojis", True):
            maximum = personality_rules["max_emojis"]

            if emoji_count > maximum:
                violations.append(
                    f"Emoji count {emoji_count} "
                    f"exceeds maximum {maximum}."
                )

        if (
            checks.get("check_slang", True)
            and not personality_rules["allow_slang"]
        ):
            slang = self.find_slang(response)

            if slang:
                violations.append(
                    "Disallowed slang: "
                    + ", ".join(slang)
                )

        return ValidationResult(
            compliant=not violations,
            violations=violations,
            word_count=word_count,
            sentence_count=sentence_count,
            emoji_count=emoji_count
        )

    @staticmethod
    def preserve_case(original, replacement):
        if original.isupper():
            return replacement.upper()

        if original[0].isupper():
            return (
                replacement[0].upper()
                + replacement[1:]
            )

        return replacement

    def replace_contractions(self, response):
        replacements = self.config[
            "contraction_replacements"
        ]

        # These contractions can have multiple meanings.
        # Leave them unchanged for manual review.
        ambiguous = {"it's", "that's", "what's"}

        response = self.normalize_apostrophes(
            response
        )

        for contraction, replacement in (
            replacements.items()
        ):
            if contraction.lower() in ambiguous:
                continue

            pattern = (
                r"\b"
                + re.escape(contraction)
                + r"\b"
            )

            response = re.sub(
                pattern,
                lambda match: self.preserve_case(
                    match.group(),
                    replacement
                ),
                response,
                flags=re.IGNORECASE
            )

        return response

    def replace_slang(self, response):
        replacements = self.config[
            "slang_replacements"
        ]

        # Only automatically replace relatively
        # straightforward informal expressions.
        safe_words = {
            "hey", "yo", "gonna", "wanna",
            "gotta", "yeah", "nope", "yep", "thx"
        }

        for word, replacement in replacements.items():
            if word.lower() not in safe_words:
                continue

            pattern = (
                r"\b" + re.escape(word) + r"\b"
            )

            response = re.sub(
                pattern,
                lambda match: self.preserve_case(
                    match.group(),
                    replacement
                ),
                response,
                flags=re.IGNORECASE
            )

        return response

    def limit_emojis(self, response, maximum):
        emojis = emoji.emoji_list(response)

        if len(emojis) <= maximum:
            return response

        # Remove excess emojis from right to left
        # so earlier character positions remain valid.
        for item in reversed(emojis[maximum:]):
            start = item["match_start"]
            end = item["match_end"]

            response = (
                response[:start] + response[end:]
            )

        return response

    def apply(
        self,
        response,
        personality="formal",
        category="ordinary"
    ):
        personality = personality.lower()

        initial = self.validate(
            response,
            personality,
            category
        )

        original = response
        corrections = []

        if initial.exempt or initial.compliant:
            return SkillResult(
                original,
                response,
                initial,
                initial,
                corrections
            )

        personality_rules = self.config[
            "personalities"
        ][personality]

        checks = self.config["validation"]

        legacy_fallback = self.config[
            "exceptions"
        ]["legacy_fallback"]

        if response == legacy_fallback:
            return SkillResult(
                original,
                response,
                initial,
                initial,
                corrections
            )

        if (
            checks.get("check_contractions", True)
            and not personality_rules[
                "allow_contractions"
            ]
        ):
            updated = self.replace_contractions(
                response
            )

            if updated != response:
                corrections.append(
                    "Expanded supported contractions."
                )
                response = updated

        if checks.get("check_emojis", True):
            updated = self.limit_emojis(
                response,
                personality_rules["max_emojis"]
            )

            if updated != response:
                corrections.append(
                    "Removed excess or disallowed emojis."
                )
                response = updated

        if (
            checks.get("check_slang", True)
            and not personality_rules["allow_slang"]
        ):
            updated = self.replace_slang(response)

            if updated != response:
                corrections.append(
                    "Replaced supported slang."
                )
                response = updated

        updated = " ".join(response.split())

        if updated != response:
            corrections.append(
                "Normalized response whitespace."
            )
            response = updated

        final = self.validate(
            response,
            personality,
            category
        )

        return SkillResult(
            original_response=original,
            response=response,
            initial_validation=initial,
            final_validation=final,
            corrections=corrections
        )

    def format_history(self, history):
        rules = self.config[
            "structured_responses"
        ]["history"]

        if not history:
            return rules["empty_message"]

        exchanges = []

        for entry in history:
            exchanges.append(
                f"{rules['user_label']} "
                f"{entry['user']}\n"
                f"{rules['bot_label']} "
                f"{entry['bot']}"
            )

        return (
            rules["heading"]
            + rules["separator"]
            + rules["separator"].join(exchanges)
        )

    def format_last_message(self, message):
        rules = self.config[
            "structured_responses"
        ]["last_message"]

        if message is None:
            return rules["empty_message"]

        return f"{rules['prefix']} {message}"

    def format_options(self, options):
        rules = self.config[
            "structured_responses"
        ]["options"]

        lines = [rules["heading"]]

        for option in options:
            lines.append(
                rules["bullet"] + option
            )

        return "\n".join(lines)
