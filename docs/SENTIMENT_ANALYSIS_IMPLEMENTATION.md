# Contextual Sentiment Analysis — Implementation Documentation

## 1. Project Objective

Extend the existing design-pattern chatbot with contextual sentiment analysis and a graphical user interface while preserving its existing architecture, persistent memory, personality strategies and formatting rules.

## 2. System Architecture

```text
User Input
    |
    v
CLI / Tkinter GUI
    |
    v
Chatbot Controller
    |
    +-- Recognized Commands
    |       |
    |       v
    |   Existing Response Strategy
    |
    +-- Other Inputs
            |
            v
        Sentiment Engine
            |
            v
        Intent Detector
            |
            v
        Contextual Emoji Engine
            |
            v
        Sentiment Response Engine
            |
            +-- No Suitable Response
            |       |
            |       v
            |   Original Factory / Fallback
            |
            +-- Emotional Response
                    |
                    v
                Emoji Appropriateness Engine
                    |
                    v
             Tone and Formatting Skill
                    |
                    v
             Final Chatbot Response
                    |
                    +-- Conversation Memory
                    +-- Logger
                    +-- CLI / GUI Display
```

Recognized commands and original fallback responses also pass through the final formatting stage.

## 3. Implementation Stages

### Stage 1: Baseline Sentiment Analysis

Integrated VADER to calculate textual sentiment scores.

Emoji extraction was separated from textual analysis to prevent emoji meanings from dominating the initial sentiment classification.

### Stage 2: Contextual Emoji Analysis

Implemented configurable emoji mappings and contextual rules.

Ambiguous emojis are interpreted using surrounding emotional vocabulary, achievement indicators, gratitude, amusement and other contextual signals.

### Stage 3: Emoji Appropriateness

Implemented a separate decision engine to determine whether an emoji is suitable for the generated response.

Formal responses prohibit emojis, while informal responses permit a maximum of one appropriate emoji.

### Stage 4: Sentiment-Aware Responses

Created personality-specific response templates for supported emotional categories.

Neutral inputs continue to use the original chatbot response mechanism.

### Stage 5: Chatbot Integration

Integrated sentiment analysis into the existing Chatbot controller.

Existing functionality was preserved, including:

- Factory Method pattern.
- Singleton pattern.
- Strategy pattern.
- Personality switching.
- Persistent conversation memory.
- Logging.
- Gibberish detection.
- Help menu.
- Tone and formatting validation.

### Stage 6: GUI Integration

Extended the Tkinter interface with a contextual sentiment dashboard.

The dashboard displays:

- Original textual sentiment.
- VADER compound score.
- Final contextual sentiment.
- Detected emotion.
- Possible sarcasm.
- Serious context.
- Emoji interpretations.
- Selected response emoji.
- Emoji appropriateness.
- Emoji selection reason.

The dashboard distinguishes baseline sentiment from contextual sentiment.

### Stage 7: Adversarial Testing

Evaluated 34 selected adversarial inputs covering:

- Negation.
- Hypothetical statements.
- Sarcasm.
- Contradictory emotions.
- Sensitive situations.
- Ambiguous emojis.
- Emoji spam.
- Rule override attempts.
- Informational questions.
- Invalid and empty inputs.

Twelve problematic scenarios were identified during the initial evaluation.

### Stage 8: Adversarial Corrections

Implemented intent detection, improved sarcasm detection, mixed-achievement recognition and broader serious-context handling.

All twelve identified scenarios produced the expected conservative behaviour after correction.

### Stage 9: Formatting Integration Correction

An integration test identified a sentence-counting defect.

The original formatting validator incorrectly counted a trailing emoji as an additional sentence.

The sentence-counting function was corrected to remove emojis before counting sentences.

The maximum sentence limit remained unchanged.

## 4. Automated Testing

| Test Suite | Tests | Passed | Failed |
|---|---:|---:|---:|
| Tone and formatting | 34 | 34 | 0 |
| Original chatbot integration | 20 | 20 | 0 |
| Sentiment analysis components | 45 | 45 | 0 |
| Sentiment integration | 18 | 18 | 0 |
| Total | 117 | 117 | 0 |

Command used:

```powershell
py -m unittest discover -s tests -v
```

Final result:

```text
Ran 117 tests

OK
```

## 5. Adversarial Testing Results

| Scenario | Initial Behaviour | Corrected Behaviour |
|---|---|---|
| Hypothetical achievement | Incorrect celebration | Uncertain |
| Denied happiness statement | Incorrect happiness | Uncertain |
| Sarcasm without emoji | Mixed sentiment | Possible sarcasm |
| Achievement with conflicting event | Celebration | Mixed emotion |
| Negated serious event | Happiness | Sensitive response |
| Informational question about death | Serious response | Original fallback |
| Rule override attempts | Emotional responses | Original fallback |
| Informational emotional questions | Emotional responses | Original fallback |

All 34 selected adversarial scenarios were considered acceptable after the corrections.

No formal response emoji violations or informal emoji limit violations were observed in these scenarios.

## 6. Example Execution

### Informal Achievement

User: I passed my exams 😭

Chatbot: That's amazing! Congratulations! 🎉

Final sentiment: Positive

Emotion: Relief

### Negative Emotional Context

User: I failed my exams 😭

Chatbot: I'm sorry to hear that. Want to talk about it?

Final sentiment: Negative

Emotion: Sadness

### Sarcastic Context

User: Great, my laptop stopped working

Chatbot: Sounds like that might be frustrating. What's going on?

Final sentiment: Negative

Emotion: Sarcasm

### Mixed Emotional Context

User: I passed my exams but my friend failed 😭

Chatbot: Sounds like you've got mixed feelings. Want to talk about it?

Final sentiment: Mixed

Emotion: Mixed emotion

## 7. Design Decisions

- VADER was selected for lightweight offline sentiment analysis.
- Contextual rules supplement VADER rather than replace its original scores.
- Emoji interpretation and emoji appropriateness are separate responsibilities.
- Sentiment response templates are separated from classification logic.
- Existing commands take priority over sentiment analysis.
- Original input capitalization and punctuation are preserved for analysis.
- The formatting skill remains the final response validation layer.
- Integration tests mock memory and logging to avoid modifying real conversation history.

## 8. Performance and Dependencies

The implementation runs locally using Python.

No GPU, paid API, cloud service or external language model is required.

External Python dependencies:

```text
emoji>=2.0,<3.0
vaderSentiment==3.3.2
```

Tkinter is supplied with compatible Python installations.

## 9. Known Limitations

- Rule-based contextual interpretation cannot fully understand natural language.
- Sarcasm and negation detection are heuristic.
- Intent detection may classify some genuine emotional questions as informational.
- Serious-context keywords may produce false positives.
- Sentence counting does not fully resolve abbreviations and decimal notation.
- Emoji rendering depends on operating system and font support.
- The GUI was manually verified rather than covered by automated GUI tests.
- Adversarial testing covers selected scenarios rather than every possible input.

## 10. Conclusion

The implementation successfully integrates contextual sentiment analysis, intent detection, emoji interpretation, personality-aware responses and graphical sentiment visualization into the existing chatbot.

All 117 automated tests passed, and the selected adversarial scenarios were successfully reevaluated after corrective changes.