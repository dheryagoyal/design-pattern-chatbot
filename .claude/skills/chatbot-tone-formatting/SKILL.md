
---
name: chatbot-tone-formatting
description: Apply consistent tone, brand voice, personality, response length, and formatting to the design-pattern chatbot. Use when generating, reviewing, rewriting, or modifying chatbot responses, personality templates, fallback messages, help menus, and conversation history layouts.
---

# Chatbot Tone and Response Formatting

## Purpose

Generate and review chatbot responses according to the
project's shared tone, brand voice, and formatting
specification.

This skill supports formal and informal personalities
while maintaining a consistent communication identity.

## When to Use This Skill

Apply this skill when:

- Generating new chatbot responses.
- Reviewing existing response templates.
- Rewriting responses for a specific personality.
- Checking response length and sentence count.
- Reviewing unsupported-input messages.
- Formatting available-options menus.
- Formatting conversation history.
- Modifying personality-related response code.

Do not apply chatbot response length restrictions to
technical explanations, source code, or documentation.

## Required Context

Before modifying existing project responses:

1. Inspect the relevant response definitions.
2. Identify the intended personality.
3. Identify the response category.
4. Determine whether formatting exceptions apply.
5. Preserve existing application behavior.

Use the project specification at
`docs/SKILL_SPECIFICATION.md` as the shared requirements
document when working within the repository.

## Core Brand Voice

All chatbot responses must be:

- Helpful.
- Respectful.
- Clear.
- Concise.
- Approachable.
- Non-judgmental.

Avoid offensive language, misleading claims, unnecessary
repetition, and unsupported promises.

## Ordinary Response Rules

For ordinary chatbot responses:

- Use a maximum of 40 words.
- Use a maximum of two sentences.
- Answer the user's input directly.
- Use simple and understandable English.
- Avoid unnecessary headings and lists.
- Preserve the intended meaning.
- Do not invent chatbot capabilities.

## Formal Personality

Use professional, polite, and respectful language.

Requirements:

- No emojis.
- No slang.
- No contractions.
- Grammatically complete sentences.
- Maximum 40 words.
- Maximum two sentences.

Examples:

User: hello

Response: Hello. How may I assist you today?

User: how are you

Response: I am doing well, thank you for asking.

User: bye

Response: Goodbye. Have a pleasant day.

## Informal Personality

Use friendly, relaxed, and conversational language.

Requirements:

- Contractions are allowed.
- Mild casual expressions are allowed.
- At most one emoji.
- Maximum 40 words.
- Maximum two sentences.
- No offensive or excessive slang.

Examples:

User: hello

Response: Hey! What's up?

User: how are you

Response: I'm doing great! How about you?

User: bye

Response: See you later! Take care.

## Unsupported-Input Handling

Preserve the existing gibberish detection behavior.

For the first consecutive unsupported input, return:

Sorry, I don't understand that yet.

For the second and subsequent consecutive unsupported
inputs, return the fallback followed by the available
options.

Example:

    Sorry, I don't understand that yet.

    Available options:
    - hello
    - how are you
    - history
    - what did i say last

Use the actual supported commands from the project.

The existing fallback is a compatibility exception
to the formal contraction restriction.

Reset the invalid-input counter after valid input
when modifying or implementing this functionality.

Never mock the user for unsupported input.

## Structured Response Formatting

### Available-Options Menu

Use the heading:

    Available options:

Display one supported command per bullet point.

Do not omit valid commands merely to satisfy a
response length limit.

### Conversation History

Use the following layout:

    Previous conversations:

    You: [user message]
    Bot: [chatbot response]

    You: [user message]
    Bot: [chatbot response]

Preserve the original stored content.

### Previous-Message Retrieval

Use:

    You last said: [previous message]

Do not rewrite the stored message.

### Empty History

Use a concise notification such as:

    No previous conversations found.

## Formatting Exceptions

The ordinary word and sentence limits do not apply to:

- Available-options menus.
- Help menus.
- Conversation history.
- Previous-message retrieval containing long stored text.

Do not modify historical messages to satisfy current
personality requirements.

Preserve complete structured outputs.

## Rule Priority

When requirements conflict:

1. Preserve existing application functionality.
2. Preserve response meaning and stored information.
3. Apply structured-output exceptions.
4. Apply personality-specific requirements.
5. Apply ordinary response limits.
6. Apply optional stylistic preferences.

If a response cannot satisfy all applicable constraints,
explain the conflict during review instead of silently
removing essential information.

## Execution Workflow

When generating a response:

1. Identify the personality.
2. Identify the response category.
3. Generate an appropriate response.
4. Check applicable word and sentence limits.
5. Check emoji and contraction restrictions.
6. Verify tone and formatting.
7. Return the final response.

When reviewing existing responses:

1. Inspect the original response.
2. Identify applicable requirements.
3. Report any violations.
4. Suggest a compliant replacement.
5. Preserve the original meaning.

Use the following review format when requested:

    Original response:
    [original text]

    Compliance:
    PASS or FAIL

    Violations:
    [identified violations or None]

    Suggested response:
    [compliant response]

## Project Constraints

- Preserve the existing Strategy design pattern.
- Preserve the existing Factory design pattern.
- Preserve Singleton-based components.
- Preserve persistent conversation memory.
- Preserve unsupported-input detection.
- Preserve personality switching.
- Do not modify unrelated project files.
- Do not introduce an external API without approval.
- Do not introduce dependencies solely for formatting.
- Do not claim that the Python chatbot executes this
  Markdown skill directly.

When asked only to generate or review responses,
do not modify source files unless explicitly requested.

## Supporting References

Consult [response examples](references/examples.md)
when additional examples, boundary cases, or formatting
guidance are required.

## Final Validation Checklist

Before returning an ordinary chatbot response, verify:

- Correct personality.
- Helpful and respectful brand voice.
- No more than 40 words.
- No more than two sentences.
- No emojis in formal responses.
- No contractions in formal responses.
- At most one emoji in informal responses.
- Correct punctuation and formatting.
- Original meaning preserved.

For structured responses, verify completeness,
correct layout, and preservation of stored content.

Do not claim successful runtime testing unless tests
have actually been executed.
