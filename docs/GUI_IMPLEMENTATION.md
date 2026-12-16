
# Graphical User Interface Implementation

## 1. Objective

Provide a lightweight graphical interface for the existing
design-pattern chatbot without replacing its core architecture.

## 2. Technology

- Python
- Tkinter
- Tkinter ttk
- Tkinter ScrolledText

No additional third-party GUI dependencies are required
when Tkinter is available in the Python installation.

## 3. Implementation

The graphical interface is implemented in gui.py using
the ChatbotGUI class.

The interface creates an instance of the existing Chatbot
class and communicates with it through get_response().

## 4. Features

- Dark-themed desktop interface.
- Scrollable conversation area.
- Colour-coded user and chatbot messages.
- Formal and informal personality selection.
- Message input field.
- Send button.
- Enter key support.
- History retrieval.
- Help button.
- Clear Screen button.
- Exit button.
- Automatic scrolling.
- Basic exception handling.

## 5. Architecture

    Graphical User Interface
              |
              v
         Chatbot Class
              |
              v
       Strategy / Factory
              |
              v
       Tone Formatting Skill
              |
              v
       Logging and Memory
              |
              v
        Graphical Output

The GUI acts as a presentation layer.

The existing chatbot remains responsible for response
generation, validation, formatting and persistent memory.

## 6. Design Decisions

The interface uses Tkinter to minimize dependencies,
resource consumption and implementation complexity.

The terminal interface remains independently available.

The Clear Screen button clears the displayed conversation
without deleting persistent conversation history.

Personality changes are synchronized between the GUI
selector and the chatbot engine.

## 7. Running the Interface

Launch the graphical interface:

    py gui.py

Launch the original terminal interface:

    py main.py

## 8. Testing

Manual GUI testing covers:

- Application startup.
- Sending messages.
- Personality switching.
- Invalid-input handling.
- History retrieval.
- Help functionality.
- Clearing the screen.
- Keyboard input.
- Application exit.

Existing automated chatbot tests can be executed using:

    py -m unittest discover -s tests -v

## 9. Limitations

- The interface uses a basic desktop layout.
- Emoji appearance depends on system font support.
- The GUI does not currently include sentiment analysis.
- GUI interactions require manual testing.
- The application uses predefined chatbot responses.

## 10. Future Integration

The interface will be extended to display contextual
sentiment analysis and response emoji decisions.

The sentiment engine will remain independent of the
graphical presentation layer so that both the terminal
and graphical interfaces can use it.
