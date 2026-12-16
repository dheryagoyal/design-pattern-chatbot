
# Design Pattern Chatbot

A Python-based conversational chatbot that demonstrates
the practical implementation of software design patterns,
persistent conversation memory, personality switching,
tone consistency, response formatting, skill-based
validation and graphical user interaction.

The project focuses on modularity, maintainability,
extensibility and consistent chatbot behaviour.

---

## 1. Project Overview

The Design Pattern Chatbot is a lightweight,
rule-based conversational application built using Python.

It combines traditional software design patterns with
a skill-based response validation system to provide
consistent and personality-aware conversations.

The chatbot supports both a command-line interface
and a graphical desktop interface.

The project currently operates locally without requiring
an external API key or a large language model.

---

## 2. Key Features

### Core Chatbot

- Rule-based conversational response generation.
- Formal and informal chatbot personalities.
- Dynamic personality switching during conversations.
- Modular and extensible architecture.
- Centralized response management.
- Graceful handling of unsupported inputs.
- Command-line and graphical interfaces.

### Conversation Memory

- Persistent conversation history.
- Automatic storage of user messages and bot responses.
- Conversation history stored locally in JSON format.
- Retrieval of previous conversations.
- Retrieval of the most recent user message.
- Conversation memory retained across application restarts.

### Gibberish and Invalid Input Detection

- Detection of unsupported or unrecognized inputs.
- Appropriate fallback responses.
- Tracking of consecutive invalid inputs.
- Automatic display of available commands after two
  consecutive invalid inputs.
- Resetting the invalid-input counter after recognized
  interactions.

### Tone, Brand Voice and Formatting

- Personality-aware response validation.
- Consistent formal and informal communication styles.
- Response length control.
- Sentence count validation.
- Slang detection.
- Contraction detection.
- Emoji detection and validation.
- Automatic correction of supported formatting violations.
- Logging of detected violations and corrections.
- Structured formatting for help menus and history.
- Preservation of the original response meaning wherever
  possible.

### Skill-Based Architecture

- Native Claude Skill implementation.
- Independent Python rule-based Skill implementation.
- Configurable validation rules.
- Reusable skill specifications.
- Automated response validation.
- Documentation and comparative analysis of both approaches.

### Graphical User Interface

- Lightweight Tkinter desktop application.
- Dark-themed graphical interface.
- Scrollable conversation area.
- Colour-coded user and chatbot messages.
- Formal and informal personality selector.
- Dynamic personality synchronization.
- Message input field.
- Send button.
- Enter key support.
- History button.
- Help button.
- Clear Screen button.
- Exit button.
- Automatic scrolling.
- Basic exception handling.
- Integration with existing chatbot functionality.

### Logging and Testing

- Centralized application logging.
- User interaction logging.
- Chatbot response logging.
- Skill violation logging.
- Skill correction logging.
- Automated unit testing.
- Automated integration testing.
- Manual graphical interface testing.

---

## 3. Software Design Patterns

The project implements three major software design patterns.

### 3.1 Singleton Pattern

The Singleton Pattern ensures that only one instance
of a class is maintained where shared state is required.

Implemented in:

- singleton.py
- logger.py
- memory.py

Applications:

- Centralized logging.
- Shared conversation memory.
- Consistent access to application state.
- Prevention of unnecessary duplicate instances.

Benefits:

- Improved resource management.
- Consistent application state.
- Centralized access to shared functionality.

### 3.2 Factory Method Pattern

The Factory Method Pattern separates object creation
from the main chatbot logic.

Implemented in:

- factory.py

Applications:

- Creation of response handlers.
- Management of fallback response handling.
- Separation of object creation and application logic.

Benefits:

- Reduced coupling.
- Easier extension of response handlers.
- Improved maintainability.

### 3.3 Strategy Pattern

The Strategy Pattern allows the chatbot to dynamically
change its conversational behaviour.

Implemented in:

- strategy.py
- personalities.py

Available strategies:

- FormalStrategy
- InformalStrategy

Applications:

- Personality-specific response generation.
- Runtime personality switching.
- Separation of conversational styles.

Benefits:

- Improved flexibility.
- Easy addition of new personalities.
- Reduced dependency between response generation
  and the chatbot controller.

---

## 4. System Architecture

The application follows a modular architecture with
separate responsibilities for presentation, response
generation, validation, memory and logging.

    User Input
        |
        v
    CLI / Graphical Interface
        |
        v
    Chatbot Controller
        |
        +--------------------------+
        |                          |
        v                          v
    Strategy Pattern         Factory Method
    Personality Responses    Response Handler
        |                          |
        +------------+-------------+
                     |
                     v
            Generated Response
                     |
                     v
          Tone and Formatting Skill
                     |
                     v
          Validation and Correction
                     |
                     v
             Final Bot Response
                     |
          +----------+----------+
          |                     |
          v                     v
    Conversation Memory       Logger
          |
          v
    Persistent JSON Storage

The validated response is returned to the active
command-line or graphical interface.

History retrieval, personality switching and other
recognized commands are handled directly by the
chatbot controller.

---

## 5. Project Structure

    design-pattern-chatbot/
    |
    |-- .claude/
    |   |-- skills/
    |       |-- chatbot-tone-formatting/
    |           |-- SKILL.md
    |           |-- references/
    |               |-- examples.md
    |
    |-- skills/
    |   |-- chatbot-tone-formatting/
    |       |-- RULE_BASED_SKILL.md
    |       |-- rules.json
    |
    |-- docs/
    |   |-- COMPARISON.md
    |   |-- RULE_BASED_TEST_RESULTS.md
    |   |-- GUI_IMPLEMENTATION.md
    |   |-- Additional project documentation
    |
    |-- tests/
    |   |-- test_tone_skill.py
    |   |-- test_chatbot_integration.py
    |
    |-- chatbot.py
    |-- main.py
    |-- gui.py
    |-- factory.py
    |-- singleton.py
    |-- strategy.py
    |-- personalities.py
    |-- responses.py
    |-- memory.py
    |-- logger.py
    |-- config.py
    |-- skill_engine.py
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |
    |-- history.json    (Generated locally)
    |-- chatbot.log     (Generated locally)

---

## 6. Module Responsibilities

| Module | Responsibility |
|---|---|
| main.py | Command-line application entry point |
| gui.py | Graphical desktop application |
| chatbot.py | Main chatbot controller |
| factory.py | Response handler creation |
| singleton.py | Singleton pattern implementation |
| strategy.py | Personality-specific strategies |
| personalities.py | Personality-specific responses |
| responses.py | Predefined response management |
| memory.py | Persistent conversation memory |
| logger.py | Centralized application logging |
| config.py | Application configuration |
| skill_engine.py | Tone and formatting validation |
| rules.json | Configurable Skill rules |
| history.json | Local conversation history |
| chatbot.log | Local application logs |
| requirements.txt | External Python dependencies |

---

## 7. Chatbot Personalities

The chatbot supports two conversational personalities.

### 7.1 Formal Personality

The formal personality provides professional,
polite and structured responses.

Characteristics:

- Professional vocabulary.
- Respectful communication.
- Complete sentences.
- No informal slang.
- No contractions.
- No emojis.
- Controlled response length.
- Consistent formatting.

Example:

    User: hello
    Bot: Hello. How may I assist you?

    User: how are you
    Bot: I am doing well. Thank you for asking.

### 7.2 Informal Personality

The informal personality provides friendly,
casual and approachable responses.

Characteristics:

- Conversational language.
- Friendly communication.
- Contractions permitted.
- Casual expressions permitted.
- Maximum of one emoji in ordinary responses.
- Controlled response length.
- Consistent conversational style.

Example:

    User: hello
    Bot: Hey! How can I help you?

    User: how are you
    Bot: I'm doing great! How about you?

### 7.3 Runtime Personality Switching

The chatbot supports changing its personality without
restarting the application.

Switch to formal:

    switch to formal

Switch to informal:

    switch to informal

The graphical interface also provides a personality
selection dropdown.

Personality changes made through typed commands are
synchronized with the graphical interface.

---

## 8. Persistent Conversation Memory

The chatbot maintains persistent conversation history
using local JSON storage.

Conversation history is managed by the
ConversationMemory class.

### Features

- Storage of user messages.
- Storage of chatbot responses.
- Automatic history loading during startup.
- Automatic history saving.
- Retrieval of recent conversations.
- Retrieval of the most recent user message.
- Memory persistence across application restarts.

### Storage Format

Conversation history is stored in history.json.

Example:

    [
        {
            "user": "hello",
            "bot": "Hello. How may I assist you?"
        },
        {
            "user": "how are you",
            "bot": "I am doing well. Thank you for asking."
        }
    ]

### Available Memory Commands

Retrieve recent conversation history:

    history

Retrieve the most recent stored user message:

    what did i say last

### Memory Management

Administrative commands such as history retrieval,
personality switching and application exit are excluded
from ordinary conversation storage.

The graphical Clear Screen button clears only the
visible conversation area.

It does not delete persistent conversation history.

The current memory system provides history storage
and retrieval. It does not perform semantic reasoning
over previous conversations.

---

## 9. Gibberish and Invalid Input Detection

The chatbot handles unsupported inputs using a
consecutive invalid-input counter.

### First Invalid Input

The chatbot returns a fallback response.

Example:

    User: asdfghjkl
    Bot: Sorry, I don't understand that yet.

### Second Consecutive Invalid Input

The chatbot returns a fallback response together
with a structured menu of available options.

Example:

    User: qwertyxyz
    Bot: Sorry, I don't understand that yet.

    Available options:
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

The invalid-input counter resets when a recognized
interaction is processed.

### Purpose

- Improve usability.
- Reduce repetitive fallback interactions.
- Help users discover supported commands.
- Guide conversations back to supported functionality.

The current implementation detects unsupported inputs
rather than performing linguistic gibberish classification.

---

## 10. Tone, Brand Voice and Formatting Skill

The project includes a dedicated Skill designed to
maintain consistent chatbot communication.

The Skill defines rules governing:

- Tone.
- Brand voice.
- Personality.
- Response length.
- Sentence count.
- Vocabulary.
- Slang.
- Contractions.
- Emoji usage.
- Structured response formatting.
- Fallback responses.
- Help menus.
- Conversation history presentation.

The Skill is implemented using two approaches:

1. Native Claude Skill.
2. Independent Python rule-based Skill.

---

## 11. Native Claude Skill

The native Claude Skill is located in:

    .claude/skills/chatbot-tone-formatting/

Main files:

    SKILL.md
    references/examples.md

### Purpose

The Claude Skill provides natural-language instructions
for maintaining consistent chatbot responses.

It defines:

- Formal communication guidelines.
- Informal communication guidelines.
- Response length restrictions.
- Emoji usage restrictions.
- Formatting standards.
- Examples of compliant responses.
- Examples of non-compliant responses.
- Response correction guidelines.

### Advantages

- Natural-language rule interpretation.
- Flexible handling of response variations.
- Context-aware interpretation when used with Claude.
- Human-readable instructions.
- Reusable Skill specification.

### Limitations

- Requires a compatible Claude environment.
- Behaviour depends on the underlying language model.
- Validation may not always be deterministic.
- Usage limits may apply depending on the environment.

The native Claude Skill was created and manually tested
separately from the Python chatbot.

The local rule-based chatbot does not directly invoke
Claude or require a Claude API key.

---

## 12. Rule-Based Skill Implementation

The Python rule-based Skill provides an independent,
locally executable validation system.

Implemented in:

    skill_engine.py

Configuration:

    skills/chatbot-tone-formatting/rules.json

Documentation:

    skills/chatbot-tone-formatting/RULE_BASED_SKILL.md

### Core Responsibilities

- Validate generated chatbot responses.
- Identify personality-specific violations.
- Detect unsupported contractions.
- Detect informal slang.
- Count emojis.
- Validate response length.
- Validate sentence count.
- Correct supported violations.
- Format structured responses.
- Log validation results.

### Response Processing Pipeline

    Generated Response
            |
            v
    Identify Active Personality
            |
            v
    Identify Response Category
            |
            v
    Initial Validation
            |
            v
    Detect Rule Violations
            |
            v
    Apply Supported Corrections
            |
            v
    Final Validation
            |
            v
    Log Validation Results
            |
            v
    Return Processed Response

### Advantages

- Runs completely locally.
- No external API requirement.
- No language model requirement.
- Deterministic validation rules.
- Configurable behaviour.
- Easy integration with the existing chatbot.
- Automated testing support.
- Low computational requirements.

---

## 13. Tone and Consistency Rules

The rule-based Skill applies different validation
rules depending on the active personality.

| Rule | Formal | Informal |
|---|---|---|
| Professional language | Required | Optional |
| Friendly communication | Required | Required |
| Informal slang | Restricted | Permitted |
| Contractions | Restricted | Permitted |
| Maximum emojis | 0 | 1 |
| Maximum ordinary response words | 40 | 40 |
| Maximum ordinary response sentences | 2 | 2 |
| Structured formatting | Supported | Supported |
| Automatic supported corrections | Enabled | Enabled |
| Violation logging | Enabled | Enabled |

The validation system distinguishes ordinary
conversational responses from structured responses.

Structured categories include:

- Help menus.
- Available command menus.
- Conversation history.
- Last-message retrieval.

These categories receive appropriate formatting
without being incorrectly restricted by ordinary
response length rules.

Legacy fallback responses may also receive specific
validation exceptions to preserve existing behaviour.

Response length and sentence count violations are
detected and reported. The engine does not arbitrarily
truncate responses when doing so could damage meaning.

---

## 14. Automatic Response Validation and Correction

The Skill validates responses before they are
returned to the user.

### Example 1: Formal Slang Detection

Original response:

    Hey! I am gonna help you.

Detected violations:

- Informal greeting.
- Informal vocabulary.

Compliant alternative:

    Hello! I am going to help you.

### Example 2: Excessive Emoji Usage

Original informal response:

    Hey! 😊😊😊

Detected violation:

- Emoji count exceeds the informal personality limit.

Corrected response:

    Hey! 😊

### Example 3: Formal Emoji Restriction

Original response:

    Hello! 😊

Corrected response:

    Hello!

### Example 4: Structured Response Formatting

History and help responses are formatted according
to their respective categories instead of being
treated as ordinary conversational responses.

### Validation Results

The Skill maintains information about:

- Initial validation results.
- Detected violations.
- Applied corrections.
- Final validation results.
- Remaining unresolved violations.

This information can be used for debugging,
testing and future application improvements.

---

## 15. Emoji Handling

The chatbot uses the Python emoji library to identify
Unicode emojis in generated responses.

Dependency:

    emoji>=2.0,<3.0

The library supports detection of Unicode emoji
characters and emoji sequences.

### Current Emoji Capabilities

- Emoji detection.
- Emoji counting.
- Emoji removal.
- Personality-specific emoji restrictions.
- Correction of excessive emoji usage.
- Validation of generated chatbot responses.

### Formal Personality

Emojis are not permitted in ordinary formal responses.

### Informal Personality

A maximum of one emoji is permitted in ordinary
informal responses.

### Current Limitations

The existing emoji system focuses on formatting
and personality compliance.

It does not currently determine the emotional meaning
of user emojis based on conversational context.

Contextual emoji interpretation and response emoji
appropriateness analysis are planned extensions.

---

## 16. Claude Skill vs Rule-Based Skill

| Feature | Claude Skill | Rule-Based Skill |
|---|---|---|
| Implementation | Natural-language instructions | Python |
| Language model required | Yes | No |
| External API required for local chatbot | Not integrated | No |
| Contextual interpretation | Model-dependent | Limited |
| Deterministic rules | Limited | Yes |
| Offline execution | Not provided here | Yes |
| Automatic validation | Model-dependent | Yes |
| Configurable rules | Yes | Yes |
| Automated Python testing | Not integrated | Yes |
| Current chatbot integration | Separate implementation | Integrated |
| Computational requirements | Model-dependent | Low |

Both implementations demonstrate different approaches
to maintaining consistent chatbot communication.

The native Claude Skill demonstrates instruction-based
behaviour control.

The rule-based Skill demonstrates deterministic,
programmatic response validation.

The current chatbot uses the rule-based Skill during
normal application execution.

Detailed comparison:

    docs/COMPARISON.md

---

## 17. Graphical User Interface

The chatbot includes a desktop graphical interface
implemented using Python Tkinter.

Main implementation:

    gui.py

### GUI Architecture

    Graphical User Interface
              |
              v
         Chatbot Class
              |
              v
      Response Generation
              |
              v
      Tone Formatting Skill
              |
              v
        Validated Response
              |
              v
        Graphical Display

The graphical interface acts as a presentation layer.

It does not replace the existing chatbot engine.

Both the command-line interface and graphical interface
use the same chatbot controller, personality strategies,
memory system and rule-based Skill.

### GUI Features

- Dark-themed desktop interface.
- Resizable application window.
- Scrollable conversation display.
- Colour-coded sender labels.
- Formal and informal personality selection.
- Dynamic personality switching.
- Text input field.
- Send button.
- Enter key support.
- Automatic scrolling.
- History retrieval.
- Help menu access.
- Clear Screen functionality.
- Exit functionality.
- Basic exception handling.

### GUI Controls

| Control | Function |
|---|---|
| Personality dropdown | Switch chatbot personality |
| Message input | Enter a user message |
| Send | Submit the current message |
| Enter key | Submit using the keyboard |
| History | Retrieve recent conversations |
| Help | Display chatbot help |
| Clear Screen | Clear the visible conversation |
| Exit | Close the application |

Typing the bye command also closes the application
after displaying the chatbot's farewell response.

### GUI Design Decisions

Tkinter was selected because it provides:

- Lightweight desktop development.
- Low computational requirements.
- Minimal dependency requirements.
- Straightforward Python integration.
- Compatibility with the existing application.

The graphical interface preserves the original
command-line functionality.

Detailed implementation documentation:

    docs/GUI_IMPLEMENTATION.md

---

## 18. Application Logging

The chatbot uses a centralized logging system
implemented using the Singleton Pattern.

Log file:

    chatbot.log

### Logged Information

- User inputs.
- Chatbot responses.
- Detected Skill violations.
- Applied Skill corrections.
- Unresolved validation violations.

### Purpose

- Debugging.
- Behaviour monitoring.
- Validation analysis.
- Development and testing.
- Identification of inconsistent responses.

The log file is generated locally and is excluded
from version control.

---

## 19. Installation and Setup

### Prerequisites

- Python 3.
- Git.
- A terminal or command prompt.
- Tkinter for graphical interface support.

The project has been developed using Python 3.13.

Visual Studio Code is recommended for development
but is not required to run the application.

### Step 1: Clone the Repository

    git clone https://github.com/dheryagoyal/design-pattern-chatbot.git

### Step 2: Navigate to the Project

    cd design-pattern-chatbot

### Step 3: Select the Main Development Branch

    git checkout final-project

### Step 4: Install Dependencies

On Windows:

    py -m pip install -r requirements.txt

Alternatively:

    python -m pip install -r requirements.txt

### Step 5: Verify Tkinter

On Windows:

    py -m tkinter

A small demonstration window should appear if
Tkinter is installed correctly.

Tkinter is included with many Python installations.
Some operating systems may require separate
installation of Tkinter support.

---

## 20. Running the Chatbot

### Command-Line Interface

On Windows:

    py main.py

Alternatively:

    python main.py

The chatbot displays a personality selection menu.

    1. Formal
    2. Informal

Select a personality and start chatting.

### Graphical User Interface

On Windows:

    py gui.py

Alternatively:

    python gui.py

The graphical application opens with the formal
personality selected by default.

The personality can be changed using the dropdown
or a supported text command.

No API key is required to run either interface.

---

## 21. Supported Commands

| Command | Description |
|---|---|
| hello | Greet the chatbot |
| hi | Greet the chatbot |
| how are you | Ask about the chatbot |
| what is your name | Retrieve chatbot identity |
| help | Display help |
| history | Retrieve recent conversation history |
| what did i say last | Retrieve the last stored user message |
| switch to formal | Activate formal personality |
| switch to informal | Activate informal personality |
| bye | End the conversation |

Commands are processed without case sensitivity.

Leading and trailing whitespace is removed before
command processing.

Unsupported inputs receive a fallback response.

---

## 22. Example Conversation

### Formal Conversation

    User: hello
    Bot: Hello. How may I assist you?

    User: how are you
    Bot: I am doing well. Thank you for asking.

    User: what is your name
    Bot: I am a chatbot designed using software design patterns.

### Personality Switching

    User: switch to informal
    Bot: Switched to informal personality.

    User: hello
    Bot: Hey! How can I help you?

    User: how are you
    Bot: I'm doing great! How about you?

### Memory Retrieval

    User: what did i say last
    Bot: Displays the most recent stored user message.

    User: history
    Bot: Displays recent stored conversation history.

### Invalid Input Handling

    User: xyzabc
    Bot: Sorry, I don't understand that yet.

    User: qwertyxyz
    Bot: Displays the fallback response and available options.

### Ending the Conversation

    User: bye
    Bot: Bye! Have an awesome day!

---

## 23. Automated Testing

The project includes automated unit and integration
tests using Python's unittest framework.

Test directory:

    tests/

### Unit Tests

File:

    tests/test_tone_skill.py

Coverage includes:

- Formal response validation.
- Informal response validation.
- Slang detection.
- Contraction detection.
- Emoji counting.
- Emoji restrictions.
- Response length validation.
- Sentence count validation.
- Automatic supported corrections.
- Structured response formatting.
- Validation result handling.

### Integration Tests

File:

    tests/test_chatbot_integration.py

Coverage includes:

- Chatbot response generation.
- Personality switching.
- Skill integration.
- Conversation memory.
- History retrieval.
- Last-message retrieval.
- Invalid-input handling.
- Help menu behaviour.
- Response consistency.

### Running All Tests

On Windows:

    py -m unittest discover -s tests -v

Alternatively:

    python -m unittest discover -s tests -v

### Running Skill Tests Separately

    py -m unittest discover -s tests -p "test_tone_skill.py" -v

### Running Integration Tests Separately

    py -m unittest discover -s tests -p "test_chatbot_integration.py" -v

Detailed rule-based testing documentation:

    docs/RULE_BASED_TEST_RESULTS.md

---

## 24. Manual GUI Testing

The graphical interface can be manually tested using
the following checklist.

- [ ] Application launches successfully.
- [ ] Formal personality is selected by default.
- [ ] User messages are displayed correctly.
- [ ] Chatbot responses are displayed correctly.
- [ ] Send button works.
- [ ] Enter key submits messages.
- [ ] Formal personality switching works.
- [ ] Informal personality switching works.
- [ ] Typed personality commands update the dropdown.
- [ ] Conversation history is retrieved correctly.
- [ ] Help button works.
- [ ] Consecutive invalid inputs display available options.
- [ ] Clear Screen clears the visible conversation.
- [ ] Persistent memory survives application restarts.
- [ ] Conversation area scrolls automatically.
- [ ] Exit button closes the application.
- [ ] The bye command closes the application.

The graphical interface has been launched successfully.

Individual controls should be verified using the
checklist before final release.

---

## 25. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Tkinter | Graphical user interface |
| JSON | Persistent memory and Skill configuration |
| Python emoji library | Unicode emoji detection |
| Regular expressions | Rule-based text validation |
| unittest | Automated testing |
| Markdown | Project documentation |
| Claude Skills | Natural-language Skill specification |
| Git | Version control |
| GitHub | Repository hosting and collaboration |
| Visual Studio Code | Development environment |

---

## 26. Privacy and Local Storage

The current chatbot operates locally.

It does not require:

- An OpenAI API key.
- A Claude API key.
- A cloud database.
- A paid language model.
- An internet connection during normal execution
  after installation.

Conversation history is stored locally in history.json.

Application logs are stored locally in chatbot.log.

These files are excluded from Git version control
through the .gitignore configuration.

Other generated files such as Python bytecode and
cache directories are also excluded.

Local conversation history and logs are stored as
ordinary files and are not encrypted.

Users should avoid entering sensitive information
into the chatbot.

---

## 27. Development Workflow

The project uses Git branches to separate major
development features.

| Branch | Purpose |
|---|---|
| main | Original repository branch |
| singleton | Singleton Pattern implementation |
| chatbot-improvements | Chatbot functionality improvements |
| final-project | Integrated project development |
| skill-implementation | Claude and rule-based Skills |
| gui-implementation | Graphical interface development |

Major features are developed in separate branches,
tested and integrated through GitHub pull requests.

This workflow helps maintain:

- Organized development.
- Feature isolation.
- Easier debugging.
- Clear commit history.
- Improved collaboration.
- Reduced integration risks.

---

## 28. Current Project Status

| Feature | Status |
|---|---|
| Singleton Pattern | Implemented |
| Factory Method Pattern | Implemented |
| Strategy Pattern | Implemented |
| Formal personality | Implemented |
| Informal personality | Implemented |
| Runtime personality switching | Implemented |
| Persistent conversation memory | Implemented |
| Conversation history retrieval | Implemented |
| Last-message retrieval | Implemented |
| Invalid-input detection | Implemented |
| Consecutive invalid-input handling | Implemented |
| Centralized logging | Implemented |
| Native Claude Skill | Implemented separately |
| Rule-based Skill | Implemented and integrated |
| Tone consistency | Implemented |
| Brand voice consistency | Implemented |
| Response formatting | Implemented |
| Response length validation | Implemented |
| Slang detection | Implemented |
| Contraction detection | Implemented |
| Emoji detection and counting | Implemented |
| Personality-specific emoji validation | Implemented |
| Automatic supported corrections | Implemented |
| Structured response formatting | Implemented |
| Automated unit tests | Implemented |
| Automated integration tests | Implemented |
| Graphical user interface | Implemented |
| GUI regression testing | In progress |
| Contextual sentiment analysis | Planned |
| Contextual user emoji interpretation | Planned |
| Response emoji appropriateness | Planned |
| Sentiment-aware response generation | Planned |
| GUI sentiment display | Planned |

---

## 29. Upcoming Feature: Contextual Sentiment Analysis

The next development phase will introduce a
contextual sentiment analysis system.

The objective is to improve the chatbot's ability
to recognize emotional signals and select appropriate
responses while maintaining personality consistency.

### Planned Text Sentiment Analysis

The system will analyze user messages to identify
sentiment categories such as:

- Positive.
- Negative.
- Neutral.
- Mixed or uncertain sentiment.

A lightweight sentiment analysis library and
custom contextual rules are planned.

### Planned Contextual Emoji Analysis

The system will interpret user emojis together
with their surrounding text.

The same emoji may communicate different emotions
depending on the context.

Example 1:

    User: I passed my exams 😭
    Possible interpretation: Happiness or relief.

Example 2:

    User: I failed my exams 😭
    Possible interpretation: Sadness or disappointment.

Example 3:

    User: That joke was hilarious 💀
    Possible interpretation: Amusement.

Example 4:

    User: Great, another assignment 🙃
    Possible interpretation: Frustration or sarcasm.

These interpretations will be treated as contextual
estimates rather than guaranteed emotional states.

### Planned Response Emoji Appropriateness

The system will determine whether using an emoji
in the chatbot's response is appropriate.

The decision will consider:

- User message sentiment.
- Contextual meaning of user emojis.
- Conversation seriousness.
- Active chatbot personality.
- Existing tone and formatting rules.
- Emotional appropriateness of the response.

Example:

    User: I passed my exams!
    Informal Bot: That's awesome! Congratulations! 🎉

    User: I passed my exams!
    Formal Bot: Congratulations on your achievement.

    User: I am having a really difficult day.
    Informal Bot: I'm sorry you're having a tough day.

The chatbot will not automatically mirror every
emoji used by the user.

### Planned Sentiment Architecture

    User Message
         |
         v
    Text Sentiment Analysis
         |
         v
    Contextual Emoji Analysis
         |
         v
    Combined Sentiment Decision
         |
         v
    Sentiment-Aware Response Selection
         |
         v
    Response Emoji Appropriateness
         |
         v
    Tone and Formatting Skill
         |
         v
    Final Chatbot Response

The existing tone and formatting Skill will remain
responsible for final personality compliance.

The planned sentiment system will extend the current
rule-based chatbot rather than replace it with a
large language model.

---

## 30. Current Limitations

- The chatbot primarily uses predefined responses.
- It does not generate unrestricted natural-language
  answers using a large language model.
- Unsupported questions receive fallback responses.
- Persistent memory supports storage and retrieval,
  not semantic conversation understanding.
- The rule-based Skill has limited contextual
  understanding.
- Slang and contraction detection depend on
  configured rules.
- Sentence counting is heuristic.
- Not every detected violation can be automatically
  corrected without changing response meaning.
- Current emoji validation focuses on formatting,
  not emotional interpretation.
- Emoji rendering in the GUI depends on system
  font support.
- GUI interaction testing is currently manual.
- Contextual sentiment analysis is not yet integrated.

---

## 31. Project Objectives

The project demonstrates the practical application of:

- Object-oriented programming.
- Software design patterns.
- Modular application architecture.
- Separation of concerns.
- Persistent data storage.
- Personality-based response generation.
- Rule-based conversational systems.
- Tone and brand voice consistency.
- Skill-based behaviour control.
- Response validation and correction.
- Unicode emoji processing.
- Graphical interface development.
- Automated software testing.
- Git-based development workflows.
- Technical documentation.

The overall objective is to build a maintainable
and extensible chatbot while exploring different
approaches to conversational behaviour management.

---

## 32. Repository

GitHub repository:

https://github.com/dheryagoyal/design-pattern-chatbot

Integrated development branch:

    final-project

---

## 33. Conclusion

The Design Pattern Chatbot combines traditional
software engineering principles with modern
conversational behaviour management techniques.

The project demonstrates how design patterns,
persistent memory, personality strategies,
skill-based validation and graphical interfaces
can be integrated into a single modular application.

The architecture provides a foundation for future
extensions, including contextual sentiment analysis
and emotionally appropriate emoji selection.

The application remains lightweight, locally
executable and independent of external language
model APIs.


---

# Contextual Sentiment Analysis Extension

## Overview

The chatbot has been extended with contextual sentiment analysis, intelligent emoji interpretation, intent detection and personality-aware emotional responses.

The implementation operates entirely locally without requiring paid APIs, cloud services or large language models.

## New Features

- VADER-based textual sentiment analysis.
- Positive, negative, neutral, mixed and uncertain sentiment classification.
- Emotional intensity detection.
- Contextual interpretation of ambiguous emojis.
- Possible sarcasm detection.
- Mixed-emotion recognition.
- Serious-context detection.
- Intent-aware response selection.
- Recognition of common rule override attempts.
- Personality-specific emotional responses.
- Context-aware emoji selection and suppression.
- Real-time sentiment visualization in the graphical interface.
- Integration with the existing Tone, Brand Voice and Formatting Skill.

## Updated Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical user interface |
| VADER | Textual sentiment analysis |
| emoji | Unicode emoji processing |
| JSON | Configurable rules and persistent memory |
| Regular expressions | Context and intent detection |
| unittest | Automated testing |
| Git and GitHub | Version control |

## Sentiment Analysis Architecture

```text
User Input
    |
    v
CLI / GUI
    |
    v
Chatbot Controller
    |
    +-- Recognized Commands
    |       |
    |       v
    |   Existing Response Mechanism
    |
    +-- Other Inputs
            |
            v
        VADER Sentiment Analysis
            |
            v
        Intent Detection
            |
            v
        Contextual Emoji Interpretation
            |
            v
        Final Sentiment Classification
            |
            v
        Sentiment Response Selection
            |
            +-- Unsupported Input --> Original Fallback
            |
            +-- Emotional Response
                    |
                    v
                Emoji Appropriateness

All Response Paths
    |
    v
Tone and Formatting Skill
    |
    v
Final Response
    |
    +-- Conversation Memory
    +-- Logging
    +-- CLI / GUI Display
```

## New Project Files

```text
design-pattern-chatbot/
|
|-- sentiment_engine.py
|-- intent_detector.py
|-- emoji_context.py
|-- emoji_appropriateness.py
|-- sentiment_responses.py
|
|-- skills/
|   |-- sentiment-analysis/
|       |-- emoji_rules.json
|       |-- SENTIMENT_ANALYSIS.md
|
|-- docs/
|   |-- SENTIMENT_ANALYSIS_IMPLEMENTATION.md
|
|-- tests/
|   |-- test_sentiment_analysis.py
|   |-- test_sentiment_integration.py
|
|-- test_sentiment_manual.py
|-- test_emoji_context_manual.py
|-- test_emoji_appropriateness_manual.py
|-- test_sentiment_responses_manual.py
|-- test_intent_manual.py
|-- test_adversarial_sentiment.py
```

## Component Responsibilities

| Component | Responsibility |
|---|---|
| sentiment_engine.py | Baseline textual sentiment and intensity |
| intent_detector.py | Identification of apparent user intent |
| emoji_context.py | Contextual emotion and emoji interpretation |
| emoji_appropriateness.py | Response emoji selection and restrictions |
| sentiment_responses.py | Personality-specific emotional response templates |
| emoji_rules.json | Configurable contextual rules |
| chatbot.py | Integration and response orchestration |
| skill_engine.py | Final tone and formatting validation |
| gui.py | Graphical interface and sentiment dashboard |

## Contextual Emoji Interpretation

The same emoji may express different emotions depending on surrounding text.

| User Input | Detected Emotion |
|---|---|
| I passed my exams 😭 | Relief |
| I failed my exams 😭 | Sadness |
| That joke was hilarious 💀 | Amusement |
| Great, another assignment 🙃 | Sarcasm |
| Thank you so much 🙏 | Gratitude |
| I passed my exams but my friend failed 😭 | Mixed emotion |
| I hope I passed my exams 😭 | Uncertain |
| 😭 | Uncertain |

## Personality-Aware Responses

### Formal Personality

User: I passed my exams 😭

Chatbot: Congratulations on your achievement. That is wonderful news.

### Informal Personality

User: I passed my exams 😭

Chatbot: That's amazing! Congratulations! 🎉

### Negative Context

User: I failed my exams 😭

Chatbot: I'm sorry to hear that. Want to talk about it?

### Sarcastic Context

User: Great, my laptop stopped working

Chatbot: Sounds like that might be frustrating. What's going on?

## Emoji Usage Policy

Formal ordinary responses do not contain emojis.

Informal ordinary responses may contain a maximum of one contextually appropriate emoji.

Emojis are suppressed in negative, neutral, mixed, uncertain, serious and potentially sarcastic contexts.

The chatbot does not blindly mirror emojis from user input.

Structured historical responses preserve their original conversation content.

## Intent Detection

The system recognizes five intent categories:

- Ordinary
- Informational
- Rule override
- Hypothetical
- Uncertain statement

Unsupported informational questions and recognized rule override attempts are routed to the original chatbot fallback.

Hypothetical and uncertain statements receive conservative responses without inappropriate celebration or emojis.

## GUI Sentiment Dashboard

The graphical interface displays:

- Original VADER sentiment.
- Compound sentiment score.
- Final contextual sentiment.
- Detected emotion.
- Possible sarcasm.
- Serious-context detection.
- Contextual emoji interpretations.
- Selected response emoji.
- Emoji appropriateness.
- Emoji selection reason.

The dashboard provides visibility into the chatbot's decision-making process. The selected response emoji represents the decision before final formatting validation.

## Installation

Install the project dependencies:

```powershell
py -m pip install -r requirements.txt
```

Dependencies:

```text
emoji>=2.0,<3.0
vaderSentiment==3.3.2
```

No API key or GPU is required.

## Running the Chatbot

Command-line interface:

```powershell
py main.py
```

Graphical user interface:

```powershell
py gui.py
```

## Automated Testing

Run the complete test suite:

```powershell
py -m unittest discover -s tests -v
```

### Final Test Results

| Test Suite | Total | Passed |
|---|---:|---:|
| Tone and formatting | 34 | 34 |
| Original chatbot integration | 20 | 20 |
| Sentiment analysis components | 45 | 45 |
| Sentiment integration | 18 | 18 |
| Total | 117 | 117 |

All 117 automated tests passed.

## Adversarial Testing

Run the manual adversarial evaluation:

```powershell
py test_adversarial_sentiment.py
```

The evaluation covers 34 selected scenarios, including:

- Emoji spam.
- Contradictory emotional signals.
- Negation.
- Hypothetical statements.
- Sarcasm.
- Sensitive situations.
- Rule override attempts.
- Unsupported informational questions.
- Ambiguous emojis.
- Invalid inputs.

Twelve initially problematic scenarios were corrected and successfully reevaluated.

No formal emoji violations or informal emoji limit violations were observed in the selected adversarial scenarios.

## Formatting Validator Improvement

During integration testing, a defect was identified in the sentence-counting function.

Trailing emojis were incorrectly counted as additional sentences.

The function was corrected to exclude emojis from sentence counting while preserving the original maximum sentence restriction.

## Documentation

- [Contextual Sentiment Analysis Skill](skills/sentiment-analysis/SENTIMENT_ANALYSIS.md)
- [Sentiment Analysis Implementation](docs/SENTIMENT_ANALYSIS_IMPLEMENTATION.md)

## Limitations

- The chatbot uses predefined response templates rather than generative AI.
- Sentiment analysis relies on VADER and contextual heuristics.
- Sarcasm, ambiguity and complex linguistic structures may be misclassified.
- Contextual rules primarily support English.
- Emoji rendering depends on system font support.
- The chatbot cannot answer arbitrary informational questions.
- The GUI has been manually tested.
- Adversarial testing does not guarantee universal accuracy or resistance to all rule override attempts.
- The chatbot is not designed for psychological assessment or professional mental health support.

## Final Project Summary

The project combines traditional software design patterns with persistent conversation memory, configurable personality strategies, tone and formatting enforcement, contextual sentiment analysis, intelligent emoji handling and a graphical user interface.

The implementation demonstrates modular software architecture, separation of responsibilities, automated testing, adversarial evaluation and iterative improvement.

All features operate locally without requiring external AI services.