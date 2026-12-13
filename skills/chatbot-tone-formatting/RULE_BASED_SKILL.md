
# Rule-Based Skill: Chatbot Tone, Brand Voice and Formatting

## 1. Skill Metadata

- Name: chatbot-tone-formatting
- Version: 1.0.0
- Implementation: Rule-based skill
- Language: Python
- Configuration format: JSON
- Execution environment: Local Python runtime
- External API required: No
- AI model required: No

## 2. Purpose

This skill provides a reusable mechanism for controlling
the tone, personality, brand voice, response length and
formatting of the design-pattern chatbot.

Unlike the Claude Agent Skill, this implementation uses
explicit configuration rules and deterministic Python
logic rather than natural-language instructions interpreted
by a large language model.

The skill is designed to execute directly within the
existing chatbot application.

## 3. Objectives

- Maintain consistent chatbot responses.
- Enforce personality-specific formatting.
- Validate measurable response constraints.
- Separate behavioural configuration from application logic.
- Preserve existing chatbot functionality.
- Support reusable and maintainable skill architecture.
- Provide predictable and repeatable validation results.

## 4. Skill Components

### 4.1 Configuration File

File: rules.json

Defines:

- Global response constraints.
- Personality-specific rules.
- Brand voice requirements.
- Structured response exceptions.
- Contraction replacements.
- Slang replacements.
- Validation settings.

### 4.2 Skill Engine

File: skill_engine.py

Responsible for:

- Loading the configuration.
- Identifying applicable rules.
- Counting words and sentences.
- Detecting contractions.
- Detecting emojis.
- Detecting configured slang.
- Applying supported formatting corrections.
- Returning validation results.

### 4.3 Chatbot Integration

File: chatbot.py

Responsible for invoking the skill engine after response
generation and before logging, memory storage and delivery
of the final response.

### 4.4 Automated Tests

File: tests/test_tone_skill.py

Responsible for verifying individual rules, boundary
conditions, structured response exceptions and expected
skill behaviour.

## 5. Global Response Rules

Ordinary chatbot responses must satisfy the following:

- Maximum 40 words.
- Maximum 2 sentences.
- No empty responses.
- Clear and respectful communication.
- Preservation of the intended meaning.
- No unsupported claims about chatbot capabilities.

Word counting uses whitespace-separated tokens.

Sentence counting uses punctuation-based detection with
documented limitations.

## 6. Formal Personality

Formal responses should be professional, polite and clear.

Rules:

- No contractions.
- No emojis.
- No configured slang.
- Maximum 40 words.
- Maximum 2 sentences.

Example:

Input:

    hello

Expected response:

    Hello. How may I assist you?

Invalid example:

    Hey bro! What's up? 😊

Possible corrected response:

    Hello. How are you?

## 7. Informal Personality

Informal responses should be friendly, approachable and
conversational while remaining respectful.

Rules:

- Contractions are permitted.
- A maximum of one emoji is permitted.
- Appropriate informal vocabulary is permitted.
- Offensive and excessive slang should be avoided.
- Maximum 40 words.
- Maximum 2 sentences.

Example:

Input:

    how are you

Expected response:

    I'm doing great! How about you?

Invalid example:

    Hey! 😊😊😊

Corrected response:

    Hey! 😊

## 8. Brand Voice

The chatbot should maintain a consistent identity
regardless of its selected personality.

The intended brand voice is:

- Helpful.
- Respectful.
- Clear.
- Approachable.
- Concise.
- Honest about supported functionality.

Formal and informal personalities represent different
communication styles rather than different capabilities.

Subjective brand voice requirements cannot be fully
guaranteed through deterministic validation alone.

## 9. Structured Response Exceptions

The ordinary response length and personality constraints
do not apply to the following structured categories:

- Help responses.
- Available options menus.
- Conversation history.
- Last-message retrieval.

These responses may require additional words, sentences
or preserved historical content.

### 9.1 Available Options

Expected format:

    Available options:
    - hello
    - hi
    - how are you

The actual menu must be generated from the supported
commands of the existing chatbot.

### 9.2 Conversation History

Expected format:

    Previous conversations:

    You: hello
    Bot: Hello. How may I assist you?

    You: how are you
    Bot: I'm doing great! How about you?

Stored messages must not be rewritten, shortened or
modified to match the current personality.

### 9.3 Last Message Retrieval

Expected format:

    You last said: hello

The retrieved message must be preserved as stored.

### 9.4 Empty History

Expected response:

    No previous conversations found.

## 10. Legacy Fallback Exception

The existing chatbot uses the fallback response:

    Sorry, I don't understand that yet.

This response is explicitly permitted to preserve
compatibility with the existing invalid-input behaviour.

The contraction in this specific response is exempt from
the formal contraction restriction.

The skill must not interfere with the consecutive
invalid-input counter or available-options mechanism.

## 11. Execution Workflow

1. Receive user input.
2. Normalize input using the existing chatbot logic.
3. Generate a response through the existing architecture.
4. Identify the active personality.
5. Identify the response category.
6. Load the applicable skill rules.
7. Validate the generated response.
8. Apply safe and supported corrections when necessary.
9. Revalidate the corrected response.
10. Record any remaining violations.
11. Continue existing logging and memory operations.
12. Return the final response.

## 12. Validation Strategy

The skill engine validates measurable properties using
deterministic operations.

These include:

- Word count.
- Sentence count.
- Contraction detection.
- Emoji count.
- Configured slang detection.
- Empty response detection.

Validation results should identify individual violations
rather than provide only a binary compliance result.

## 13. Correction Strategy

Supported corrections may include:

- Expanding known unambiguous contractions.
- Removing disallowed emojis.
- Limiting informal emoji usage.
- Replacing configured slang when context permits.
- Normalizing ordinary response whitespace.

Corrections must not arbitrarily truncate meaningful
content to satisfy a length restriction.

If a violation cannot be corrected safely, the engine
should report the unresolved violation.

The engine must not claim that an unresolved response
is compliant.

## 14. Existing Design Patterns

The skill must preserve the existing architecture.

### Strategy Pattern

The formal and informal strategies continue to generate
personality-specific responses.

### Factory Pattern

The existing response factory continues to handle
unsupported input through its response handlers.

### Singleton Pattern

Existing singleton components remain responsible for
their original shared-state functionality.

### Separation of Concerns

The skill engine manages response validation and
formatting independently of response generation.

## 15. Extensibility

The configuration-driven architecture allows developers
to modify supported rules without rewriting the main
chatbot application.

Possible future extensions include:

- Additional personalities.
- Custom response length limits.
- Additional formatting templates.
- Domain-specific terminology.
- Multilingual validation.
- Multiple independent skills.
- Configurable skill execution pipelines.

## 16. Limitations

- Rule-based validation cannot fully understand context.
- Subjective tone cannot be guaranteed automatically.
- Dictionary-based slang detection has limited coverage.
- Some contractions have ambiguous meanings.
- Punctuation-based sentence counting has edge cases.
- Unicode emoji detection requires careful handling.
- Meaning preservation cannot be guaranteed for every
  possible automated rewrite.
- Configuration changes require regression testing.

## 17. Testing Requirements

The implementation must be tested for:

- Formal response compliance.
- Informal response compliance.
- Contraction detection and correction.
- Emoji restrictions.
- Word count boundaries.
- Sentence count boundaries.
- Structured response exceptions.
- Conversation history preservation.
- Legacy fallback compatibility.
- Consecutive invalid-input behaviour.
- Personality switching.
- Persistent memory compatibility.

## 18. Comparison with Claude Agent Skills

The Claude implementation uses natural-language
instructions interpreted by an AI model.

The rule-based implementation uses explicit configuration
and deterministic program logic.

Claude provides greater flexibility for subjective tone
interpretation and natural-language rewriting.

The rule-based implementation provides greater
predictability for supported measurable constraints.

Both approaches implement the same underlying skill
concept through different execution mechanisms.

## 19. Completion Criteria

The implementation is considered complete when:

- The JSON configuration loads successfully.
- The skill engine validates measurable constraints.
- Supported corrections operate correctly.
- The chatbot invokes the skill during execution.
- Existing chatbot features remain functional.
- Automated tests are executed successfully.
- Known limitations are documented.

## 20. Implementation Status

Status: COMPLETE

The configuration, skill engine, chatbot integration,
unit tests and integration tests have been implemented.

The rule-based skill is operational within the existing
Python chatbot.

Detailed testing results are available in:

    docs/RULE_BASED_TEST_RESULTS.md
