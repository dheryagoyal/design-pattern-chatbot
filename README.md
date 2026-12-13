# Simple Conversational Chatbot using Design Patterns

## Overview

This project is a simple rule-based conversational chatbot developed in Python to demonstrate the practical use of multiple **Object-Oriented Design Patterns**.

The chatbot can respond to basic user inputs, maintain different conversational personalities, and record interactions using a logger.

The project demonstrates the following design patterns:

* **Singleton Design Pattern** – used for shared components such as the Logger and Configuration Manager.
* **Factory Method Pattern** – used to create appropriate response handlers based on user input.
* **Strategy Design Pattern** – used to dynamically change the chatbot's personality, such as Formal or Informal.
* **Logger** – used to record user interactions and chatbot responses.

The main purpose of this project is to understand how design patterns can be applied to organize a small software application in a clean, modular, and maintainable way.

---

## Objectives

The main objectives of this project are to:

* Build a basic conversational chatbot using Python.
* Understand and implement the **Singleton Design Pattern**.
* Understand and implement the **Factory Method Pattern**.
* Understand and implement the **Strategy Design Pattern**.
* Apply Object-Oriented Programming principles in a practical project.
* Maintain conversation logs using a centralized Logger.
* Allow the chatbot's personality to be changed dynamically.
* Create a modular structure that can be extended in the future.

---

## Features

The chatbot provides the following features:

### 1. Basic Conversation

The chatbot can respond to common inputs such as:

* Hello
* Hi
* How are you?
* What is your name?
* Help
* Goodbye

For inputs that are not recognized, the chatbot provides a default response.

### 2. Multiple Personalities

The user can choose the chatbot's conversational personality.

Currently supported personalities are:

* **Formal**
* **Informal**

For example:

**Formal:**

```text
User: Hello

Bot: Good day. How may I assist you?
```

**Informal:**

```text
User: Hello

Bot: Hey! What's up? How can I help?
```

The personality can also be changed during the conversation.

---

## Design Patterns Used

### Singleton Design Pattern

The **Singleton Pattern** ensures that only one instance of a particular class exists throughout the application.

In this project, Singleton is used for shared components such as:

* Logger
* Configuration Manager

This ensures that different parts of the chatbot access the same shared instance.

#### Benefits

* Prevents unnecessary object creation.
* Maintains consistent shared state.
* Provides a single access point to shared resources.
* Makes resource management easier.

---

### Factory Method Pattern

The **Factory Method Pattern** is used to create the appropriate response handler based on the user's input.

Instead of the main chatbot containing a large number of conditional statements for creating different response objects, the Factory handles the creation process.

For example:

```text
User Input
    |
    v
Response Factory
    |
    +---- Greeting Response
    |
    +---- Question Response
    |
    +---- Goodbye Response
    |
    +---- Default Response
```

This makes the chatbot easier to extend with new response types.

---

### Strategy Design Pattern

The **Strategy Pattern** is used to allow the chatbot to change its conversational behavior dynamically.

Different personality strategies are implemented separately.

Currently:

```text
Personality
    |
    +---- Formal Strategy
    |
    +---- Informal Strategy
```

The chatbot can switch between these strategies at runtime without changing its core logic.

This keeps different conversation styles separated and makes it easier to add new personalities in the future.

Possible future personalities could include:

* Professional
* Friendly
* Humorous
* Concise

---

## Logger

The chatbot includes a Logger that records user interactions and chatbot responses.

Example:

```text
[2026-10-04 09:10:02] User: Hello
[2026-10-04 09:10:02] Bot: Good day. How may I assist you?

[2026-10-04 09:10:10] User: How are you?
[2026-10-04 09:10:10] Bot: I am doing well, thank you for asking.
```

The Logger uses the **Singleton Pattern**, ensuring that the application maintains one centralized logging instance.

---

## How the Chatbot Works

The general flow of the application is:

```text
                 User
                  |
                  v
             User Input
                  |
                  v
               Chatbot
                  |
          +-------+-------+
          |               |
          v               v
       Factory         Strategy
          |               |
          v               v
   Response Handler   Personality
          |               |
          +-------+-------+
                  |
                  v
              Response
                  |
                  v
                Logger
              (Singleton)
```

### Example Interaction

```text
Bot: Welcome to the chatbot!
Bot: Choose a personality:
     1. Formal
     2. Informal

User: 2

Bot: Informal personality selected.

User: Hello

Bot: Hey! What's up? How can I help?

User: What is your name?

Bot: I'm your chatbot. Nice to meet you!

User: Bye

Bot: See you later!
```

---

## Project Structure

```text
conversation-chatbot/
│
├── main.py
├── chatbot.py
│
├── singleton.py
├── logger.py
├── config.py
│
├── factory.py
├── responses.py
│
├── strategy.py
├── personalities.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

### File Descriptions

| File               | Purpose                                      |
| ------------------ | -------------------------------------------- |
| `main.py`          | Starts and runs the chatbot                  |
| `chatbot.py`       | Contains the main chatbot logic              |
| `singleton.py`     | Provides Singleton functionality             |
| `logger.py`        | Records chatbot interactions                 |
| `config.py`        | Stores application configuration             |
| `factory.py`       | Creates appropriate response handlers        |
| `responses.py`     | Contains different response handlers         |
| `strategy.py`      | Defines the Strategy interface               |
| `personalities.py` | Implements Formal and Informal personalities |
| `requirements.txt` | Contains project dependencies                |
| `.gitignore`       | Specifies files that should not be uploaded  |
| `README.md`        | Project documentation                        |

---

## Technologies Used

* **Python 3**
* Object-Oriented Programming
* Singleton Design Pattern
* Factory Method Pattern
* Strategy Design Pattern
* File-based Logging

The project is intentionally implemented using basic Python features without requiring external AI or Large Language Model APIs.

---

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/dheryagoyal/conversation-chatbot.git
```

### 2. Navigate to the project

```bash
cd conversation-chatbot
```

### 3. Run the chatbot

```bash
python main.py
```

The chatbot will start in the terminal and guide the user through the personality selection and conversation.

---

## Example

```text
====================================
       Conversational Chatbot
====================================

Choose your personality:

1. Formal
2. Informal

Enter your choice: 1

Formal personality selected.

You: hello

Bot: Good day. How may I assist you?

You: how are you?

Bot: I am doing well, thank you for asking.

You: bye

Bot: Goodbye. Have a pleasant day.
```

---

## Why Use Design Patterns?

A simple chatbot can be implemented using only conditional statements. However, as the application grows, putting all the logic into one file can make the code difficult to maintain.

Design patterns help separate different responsibilities.

In this project:

* **Singleton** manages shared resources.
* **Factory Method** manages response object creation.
* **Strategy** manages different chatbot personalities.
* **Logger** records application activity.

This separation makes the project easier to understand, maintain, test, and extend.

---

## Future Improvements

Possible future improvements include:

* Adding more chatbot personalities.
* Adding more response categories.
* Adding conversation history.
* Adding file-based persistent memory.
* Adding a graphical user interface using Tkinter.
* Adding Natural Language Processing.
* Connecting the chatbot to an LLM API.
* Adding unit tests.
* Supporting multiple languages.

---

## Conclusion

This project demonstrates how multiple design patterns can be combined to build a simple but modular conversational chatbot.

The **Singleton Pattern** provides centralized shared resources, the **Factory Method Pattern** manages the creation of response handlers, and the **Strategy Pattern** allows the chatbot's personality to be changed dynamically.

Although the chatbot itself is intentionally simple, the architecture demonstrates how design patterns can improve code organization, maintainability, flexibility, and scalability in larger software applications.

---

# Tone, Brand Voice and Formatting Skills

This project includes two implementations of a reusable
chatbot tone and formatting skill.

## 1. Claude Agent Skill

The Claude implementation defines reusable behavioural
instructions for response generation, review and formatting.

Location:

    .claude/skills/chatbot-tone-formatting/

Components:

- SKILL.md
- references/examples.md

The skill can be packaged and uploaded to a compatible
Claude environment or used with Claude Code.

Explicit invocation:

    /chatbot-tone-formatting

The Claude skill is independent of the Python chatbot
runtime.

## 2. Rule-Based Skill

The rule-based implementation executes directly inside
the Python chatbot.

It uses configuration-driven validation and supported
automatic corrections.

Components:

    skill_engine.py
    skills/chatbot-tone-formatting/rules.json
    skills/chatbot-tone-formatting/RULE_BASED_SKILL.md

Supported features:

- Formal and informal personality rules.
- Maximum 40 words for ordinary responses.
- Maximum two sentences for ordinary responses.
- Contraction detection and supported correction.
- Unicode-aware emoji detection.
- Slang detection and supported correction.
- Structured response exceptions.
- Conversation history preservation.
- Configurable formatting.
- Violation logging.
- Validation before and after correction.

Unresolved violations are reported rather than silently
removing meaningful content.

## 3. Installation

Install the required Python dependencies:

    py -m pip install -r requirements.txt

Run the chatbot:

    py main.py

On systems without the Windows Python launcher,
use python or python3 instead of py.

## 4. Supported Commands

- hello
- hi
- how are you
- what is your name
- help
- bye
- switch to formal
- switch to informal
- history
- what did i say last

Two consecutive unsupported inputs display the
available options menu.

Conversation history persists between executions.

## 5. Rule-Based Skill Architecture

    User Input
        |
        v
    Strategy / Factory
        |
        v
    Generated Response
        |
        v
    Tone Formatting Skill <--- rules.json
        |
        v
    Validation and Correction
        |
        v
    Logging and Persistent Memory
        |
        v
    Final Response

The existing design patterns remain responsible for
their original functionality.

## 6. Automated Testing

Run the complete test suite:

    py -m unittest discover -s tests -v

Test files:

    tests/test_tone_skill.py
    tests/test_chatbot_integration.py

The tests cover measurable formatting constraints,
boundary conditions, supported corrections, personality
switching, history preservation, invalid-input handling
and compatibility with existing response templates.

## 7. Documentation

- [Skill Research](docs/SKILL_RESEARCH.md)
- [Implementation Plan](docs/IMPLEMENTATION_PLAN.md)
- [Skill Specification](docs/SKILL_SPECIFICATION.md)
- [Test Plan](docs/TEST_PLAN.md)
- [Claude Test Results](docs/TEST_RESULTS.md)
- [Implementation Comparison](docs/COMPARISON.md)
- [Claude Skill](.claude/skills/chatbot-tone-formatting/SKILL.md)
- [Rule-Based Skill](skills/chatbot-tone-formatting/RULE_BASED_SKILL.md)

## 8. Limitations

The Claude implementation is model-dependent and may
produce different outputs across executions.

The rule-based implementation cannot fully understand
subjective tone or semantic meaning.

Sentence counting and dictionary-based language
detection have known limitations.

The rule-based skill does not require Claude,
an AI subscription or an external API.

## 9. Future Improvements

- Multiple reusable skills.
- Configurable skill execution pipelines.
- Improved sentence detection.
- Expanded contraction and slang dictionaries.
- Additional personalities.
- Multilingual support.
- Hybrid AI generation and deterministic validation.
