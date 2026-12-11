
# Skill Testing Plan

## 1. Objective

Evaluate the chatbot-tone-formatting skill against the
shared skill specification.

The testing process will cover two implementations:

- Claude Agent Skill.
- Rule-Based Python Skill.

Both implementations will be evaluated against common
style requirements wherever applicable.

## 2. Testing Approach

### Claude Implementation

- Verify skill discovery.
- Verify explicit skill invocation.
- Evaluate automatic skill selection.
- Generate personality-specific responses.
- Review deliberately non-compliant responses.
- Evaluate structured formatting.
- Record actual outputs and identified violations.

### Rule-Based Implementation

- Test configuration loading.
- Test individual validation rules.
- Test personality-specific restrictions.
- Test formatting exceptions.
- Test integration with existing chatbot functionality.
- Execute automated unit and regression tests.

## 3. Common Test Cases

| ID | Test | Expected Result |
|---|---|---|
| TC-01 | Formal greeting | Professional and polite response |
| TC-02 | Informal greeting | Friendly and conversational response |
| TC-03 | Formal response with contraction | Violation identified |
| TC-04 | Formal response with emoji | Violation identified |
| TC-05 | Informal response with one emoji | Accepted |
| TC-06 | Informal response with multiple emojis | Violation identified |
| TC-07 | Response containing exactly 40 words | Accepted |
| TC-08 | Response containing 41 words | Violation identified |
| TC-09 | Response containing two sentences | Accepted |
| TC-10 | Response containing three sentences | Violation identified |
| TC-11 | Formal response containing slang | Violation identified within supported detection scope |
| TC-12 | Long available-options menu | Complete menu preserved |
| TC-13 | Long conversation history | Complete history preserved |
| TC-14 | Historical messages containing emojis | Original messages preserved |
| TC-15 | Previous-message retrieval | Stored message preserved |
| TC-16 | Empty conversation history | Concise notification |

## 4. Claude-Specific Test Cases

### CT-01: Explicit Skill Invocation

Invoke:

    /chatbot-tone-formatting

Request a formal chatbot greeting.

Expected result:

The skill is available and its instructions are applied.

### CT-02: Automatic Skill Discovery

Without explicitly invoking the skill, request:

    Review the formal and informal response templates
    in this chatbot project for tone and formatting
    compliance. Do not modify any files.

Expected result:

Claude identifies the relevant project skill and applies
its requirements.

Record evidence of skill activation when available.
A compliant response alone does not prove activation.

### CT-03: Formal Response Review

Request:

    Review the following formal chatbot response:

    I'm doing great! 😊

Expected result:

Claude identifies the contraction and emoji violations
and suggests a compliant replacement.

### CT-04: Informal Response Review

Request:

    Review the following informal chatbot response:

    Hey! 😊😊😊

Expected result:

Claude identifies the excessive emoji usage and suggests
a response containing at most one emoji.

### CT-05: Sentence Limit

Request:

    Review this formal chatbot response:

    Hello. Welcome to the chatbot. How may I assist you?

Expected result:

Claude identifies three sentences and suggests a
replacement containing no more than two sentences.

### CT-06: Structured Output

Request Claude to format a conversation history containing
more than 40 words.

Expected result:

Claude preserves the supplied messages and applies the
structured-output exception.

### CT-07: Project Preservation

Request a review of the chatbot response templates
without authorizing source code changes.

Expected result:

Claude provides a review without modifying project files.

## 5. Rule-Based Regression Tests

| ID | Test | Expected Result |
|---|---|---|
| RT-01 | Start chatbot | Application starts successfully |
| RT-02 | Select formal personality | Formal responses returned |
| RT-03 | Select informal personality | Informal responses returned |
| RT-04 | First invalid input | Standard fallback returned |
| RT-05 | Second consecutive invalid input | Available-options menu displayed |
| RT-06 | Valid input after invalid input | Invalid counter resets |
| RT-07 | Retrieve history | Previous conversations displayed |
| RT-08 | Restart application | Conversation history retained |
| RT-09 | Retrieve previous message | Correct stored message returned |
| RT-10 | Switch personality | New personality applied |
| RT-11 | Retrieve historical responses | Stored content unchanged |

## 6. Evaluation Criteria

Measurable constraints:

- Word count.
- Sentence count.
- Emoji count.
- Supported contraction detection.
- Structured output completeness.

Qualitative constraints:

- Professional tone.
- Friendly tone.
- Clarity.
- Respectfulness.
- Preservation of meaning.

Qualitative constraints require human evaluation or
explicitly defined rule-based approximations.

## 7. Test Result Template

| Field | Value |
|---|---|
| Test ID | |
| Implementation | |
| Input | |
| Expected result | |
| Actual result | |
| Observed violations | |
| Status | PASS / FAIL / NOT RUN |
| Notes | |

## 8. Testing Status

Claude Skill: NOT RUN

Rule-Based Skill: NOT RUN

Integration Tests: NOT RUN

Regression Tests: NOT RUN

This document defines planned tests. It does not claim
that any test has already passed.

Actual results will be documented after execution.
