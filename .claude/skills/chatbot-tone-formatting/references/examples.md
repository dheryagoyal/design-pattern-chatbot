
# Tone and Formatting Reference Examples

## 1. Purpose

This document provides positive examples, negative examples,
boundary cases, and structured-output examples for the
chatbot-tone-formatting skill.

These examples illustrate expected behavior and are not
records of completed tests.

## 2. Formal Personality Examples

| Input | Expected Response |
|---|---|
| hello | Hello. How may I assist you today? |
| how are you | I am doing well, thank you for asking. |
| bye | Goodbye. Have a pleasant day. |
| thank you | You are welcome. |
| good morning | Good morning. How may I assist you? |

Inputs are illustrative and do not automatically become
supported commands in the Python chatbot.

## 3. Informal Personality Examples

| Input | Expected Response |
|---|---|
| hello | Hey! What's up? |
| how are you | I'm doing great! How about you? |
| bye | See you later! Take care. |
| thank you | No problem! |
| good morning | Morning! Hope you're doing well. |

## 4. Formal Tone Violations

Original:

    Hey bro! What's up?

Violations:

- Casual slang.
- Contraction.
- Inappropriate formal tone.

Suggested response:

    Hello. How may I assist you today?

---

Original:

    I'm doing great! 😊

Violations:

- Contraction.
- Emoji.

Suggested response:

    I am doing well, thank you.

## 5. Informal Tone Violations

Original:

    Greetings, esteemed individual. I sincerely hope
    that your present circumstances are satisfactory.

Violation:

- Excessively formal language for the intended personality.

Suggested response:

    Hey! Hope you're doing well.

---

Original:

    Hey!!! 😊😊😊

Violations:

- More than one emoji.
- Excessive punctuation.

Suggested response:

    Hey! 😊

## 6. Sentence Count Examples

Valid ordinary response:

    Hello. How may I assist you today?

Sentence count: 2

Invalid ordinary response:

    Hello. Welcome to the chatbot. How may I assist you?

Sentence count: 3

Suggested response:

    Hello, and welcome to the chatbot. How may I assist you?

Sentence count: 2

## 7. Word Count Boundary Examples

### Valid: Exactly 40 Words

    Hello and welcome to our chatbot, where you can explore
    supported commands, select a preferred personality, and
    review previous conversations whenever needed. Please
    enter a supported command to continue, or consult the
    available options for guidance if you require assistance.

Expected result: PASS for word count.

### Invalid: 41 Words

    Hello and welcome to our chatbot, where you can explore
    supported commands, select a preferred personality, and
    review previous conversations whenever needed. Please
    enter a supported command to continue, or consult the
    available options for guidance if you require further assistance.

Expected result: FAIL for word count.

Word counts use whitespace-separated words for these examples.

## 8. Unsupported-Input Examples

### First Invalid Input

User:

    asdfgh

Expected response:

    Sorry, I don't understand that yet.

### Second Consecutive Invalid Input

User:

    xyzabc

Expected response:

    Sorry, I don't understand that yet.

    Available options:
    - hello
    - how are you
    - history
    - what did i say last

The complete menu must reflect actual supported commands.

### Counter Reset

Input sequence:

    asdfgh
    hello
    xyzabc

Expected behavior:

- First input returns the fallback.
- Second input returns a valid greeting.
- Third input returns only the fallback.

## 9. Conversation History Example

User:

    history

Expected layout:

    Previous conversations:

    You: hello
    Bot: Hello. How may I assist you today?

    You: how are you
    Bot: I am doing well, thank you.

Expected behavior:

- Original stored messages are preserved.
- User and chatbot labels are consistent.
- Ordinary length limits do not truncate history.

## 10. Previous-Message Retrieval

User:

    what did i say last

Expected response:

    You last said: how are you

The stored message must be retrieved rather than invented.

## 11. Empty History

User:

    history

Expected response when no history exists:

    No previous conversations found.

## 12. Personality Switching

A formal response should remain professional.

An informal response should remain conversational.

Switching personalities must not rewrite messages already
stored in conversation history.

## 13. Structured Output Exceptions

An available-options menu may exceed 40 words.

Conversation history may exceed two sentences.

A previous user message may contain emojis, contractions,
or informal vocabulary.

These cases must preserve their original information.

## 14. Example Compliance Review

Original response:

    I'm happy to help! 😊

Personality:

    Formal

Compliance:

    FAIL

Violations:

- Contains a contraction.
- Contains an emoji.

Suggested response:

    I am happy to help.

## 15. Evaluation Guidance

For each test case, record:

- Test identifier.
- Selected personality.
- Input or original response.
- Applicable constraints.
- Actual generated response.
- Observed word count.
- Observed sentence count.
- Identified violations.
- Pass or fail result.
- Additional observations.

Do not record an example as a successful test until
the implementation has actually been evaluated.
