
# Research on Agent Skills and Claude Skills

## 1. Introduction

Artificial intelligence assistants often require repeated
instructions to perform specialized tasks consistently.
Agent Skills address this problem by packaging reusable
instructions and supporting resources into modular units.

This research explores Claude Skills and investigates how
the same concept can be adapted to a traditional rule-based
chatbot.

The selected application is tone, brand voice, response
length, and formatting control.

## 2. Research Objectives

- Understand the concept of Agent Skills.
- Study the structure and execution of Claude Skills.
- Understand skill discovery and progressive disclosure.
- Investigate deterministic alternatives to LLM-based skills.
- Design two implementations for the existing chatbot.
- Compare their flexibility, reliability, and limitations.

## 3. What Are Agent Skills?

An Agent Skill is a reusable package of instructions and
optional supporting resources that enables an AI agent to
perform a specialized task.

Skills allow developers to separate task-specific knowledge
from the core application.

Instead of repeatedly supplying the same instructions,
developers can maintain a reusable skill that the agent
consults when performing relevant tasks.

Example applications include:

- Tone and brand voice management.
- Code review.
- Document generation.
- Data analysis.
- Response formatting.
- Workflow automation.

## 4. Structure of a Claude Skill

A skill requires a SKILL.md file. Additional resources
may be included when necessary.

Typical directory structure:

    skill-name/
    |-- SKILL.md
    |-- references/
    |-- scripts/
    |-- assets/

SKILL.md contains metadata and operational instructions.

The metadata is represented using YAML frontmatter.
The instructions are represented using Markdown.

Example:

    ---
    name: chatbot-tone-formatting
    description: Applies tone and formatting rules to
      chatbot response generation and review.
    ---

    # Instructions

    Generate concise and respectful responses.

The name identifies the skill, while the description
communicates its purpose and relevant use cases.

## 5. Skill Discovery and Invocation

Claude Code supports project-specific skills located at:

    .claude/skills/<skill-name>/SKILL.md

Claude can select a relevant skill based on its description.

Users can also explicitly invoke a skill through a
slash command.

For this project, the command will be:

    /chatbot-tone-formatting

Automatic invocation and explicit invocation will be
evaluated separately during testing.

## 6. Progressive Disclosure

Progressive disclosure reduces unnecessary context usage
by separating basic skill information from detailed
instructions and supporting resources.

The three conceptual levels are:

### Level 1: Metadata

The agent receives identifying information that helps
determine whether the skill is relevant.

### Level 2: Instructions

When the skill is activated, the agent receives the
detailed instructions contained in SKILL.md.

### Level 3: Supporting Resources

Additional examples, references, and scripts can be
consulted when required.

This approach supports modularity and avoids including
every available instruction in every task.

## 7. Skills Versus Ordinary Prompts

An ordinary prompt generally provides instructions for
a particular interaction.

A skill packages instructions into a reusable,
maintainable project resource.

Skills can be version-controlled, shared with team
members, and updated independently.

However, both rely on the capabilities of the underlying
language model when interpreting natural-language rules.

## 8. Skills Versus Rule-Based Systems

A language model interprets instructions using learned
language understanding and contextual reasoning.

A traditional rule-based system executes explicit
conditions and predefined operations.

The existing chatbot uses predefined responses rather
than an LLM.

Consequently, it cannot independently interpret
natural-language instructions from SKILL.md.

A separate execution mechanism is required to apply
equivalent rules inside the Python application.

## 9. Proposed Rule-Based Adaptation

The rule-based implementation will represent executable
style constraints using structured configuration.

A JSON configuration file will define properties such as:

- Maximum response length.
- Maximum sentence count.
- Allowed emoji count.
- Personality-specific vocabulary restrictions.
- Formatting requirements.
- Exceptions for structured responses.

A Python skill engine will load the configuration,
apply supported transformations, and validate responses.

Subjective properties such as friendliness cannot be
perfectly measured through deterministic rules.

Therefore, personality-specific response templates will
remain important for maintaining the intended tone.

This implementation is inspired by Agent Skills but is
not a native Claude Skill execution environment.

## 10. Application to the Existing Chatbot

The existing project implements a rule-based chatbot
using software design patterns.

Its established functionality includes:

- Formal and informal personalities.
- Strategy-based response behavior.
- Factory-based response handling.
- Singleton-based components.
- Persistent conversation memory.
- Unsupported-input detection.
- Available-options menus.

The proposed skill will standardize response presentation
without unnecessarily changing these features.

## 11. Tone, Brand Voice, and Formatting

### Tone

Tone describes the manner in which a response is expressed.

The formal personality should communicate professionally.
The informal personality should communicate casually.

### Brand Voice

Brand voice represents the consistent communication
identity of the chatbot.

Both personalities should remain helpful, respectful,
clear, and approachable.

### Formatting

Formatting defines the structural presentation of output.

Examples include:

- Concise ordinary responses.
- Consistent menu headings.
- Bullet-point options.
- Structured conversation history.
- Predictable error messages.

## 12. Benefits of the Claude Implementation

- Reusable natural-language instructions.
- Flexible response generation.
- Context-sensitive interpretation.
- Reduced repetition of development instructions.
- Easy distribution through version control.
- Support for examples and reference documents.

## 13. Limitations of the Claude Implementation

- Requires access to a compatible AI agent.
- Instructions do not guarantee perfect compliance.
- Outputs may vary between executions.
- Subjective style requirements require evaluation.
- The existing Python chatbot cannot execute the skill
  independently.

## 14. Benefits of the Rule-Based Implementation

- No external AI API required.
- Predictable execution.
- Explicit validation of measurable constraints.
- Offline operation.
- Straightforward automated testing.
- Integration with the existing Python application.

## 15. Limitations of the Rule-Based Implementation

- Limited natural-language understanding.
- Cannot reliably measure every subjective tone property.
- Requires predefined transformations or templates.
- New rule types may require additional Python code.
- Poorly designed transformations may alter meaning.

## 16. Research Conclusion

Agent Skills provide a useful approach to organizing
reusable task-specific instructions.

The Claude implementation will demonstrate instruction-
based style control through an AI agent.

The rule-based implementation will demonstrate how
similar requirements can be represented as executable
configuration and deterministic validation logic.

Both implementations will use a common specification
to support meaningful comparison.

## 17. References

1. Claude Code Documentation: Extend Claude with Skills
   https://code.claude.com/docs/en/skills

2. Agent Skills Open Standard: Specification
   https://agentskills.io/specification

3. Python Standard Library: JSON
   https://docs.python.org/3/library/json.html

4. Python Standard Library: Unit Testing
   https://docs.python.org/3/library/unittest.html

The first two references establish the Agent Skills
architecture. The Python references are implementation
resources for the proposed rule-based version.
