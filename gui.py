
import tkinter as tk

from tkinter import scrolledtext, ttk

from chatbot import Chatbot
from strategy import FormalStrategy, InformalStrategy


class ChatbotGUI:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Design Pattern Chatbot"
        )

        self.root.geometry("950x850")

        self.root.minsize(650, 650)

        self.root.configure(bg="#111827")

        self.bot = Chatbot(FormalStrategy())

        self.personality = tk.StringVar(
            value="Formal"
        )

        self.create_widgets()

        self.display_message(
            "Bot",
            "Welcome! Select a personality and start chatting."
        )


    def create_widgets(self):

        # Application header.
        tk.Label(
            self.root,
            text="Design Pattern Chatbot",
            font=("Segoe UI", 22, "bold"),
            bg="#111827",
            fg="white"
        ).pack(pady=(15, 3))

        tk.Label(
            self.root,
            text=(
                "Tone, Formatting and "
                "Contextual Sentiment Analysis"
            ),
            font=("Segoe UI", 11),
            bg="#111827",
            fg="#9ca3af"
        ).pack(pady=(0, 10))

        # Personality selection.
        personality_frame = tk.Frame(
            self.root,
            bg="#111827"
        )

        personality_frame.pack(pady=5)

        tk.Label(
            personality_frame,
            text="Personality:",
            font=("Segoe UI", 11),
            bg="#111827",
            fg="white"
        ).pack(side=tk.LEFT, padx=5)

        self.personality_selector = ttk.Combobox(
            personality_frame,
            textvariable=self.personality,
            values=["Formal", "Informal"],
            state="readonly",
            width=15
        )

        self.personality_selector.pack(
            side=tk.LEFT,
            padx=5
        )

        self.personality_selector.bind(
            "<<ComboboxSelected>>",
            self.switch_personality
        )

        # Conversation display.
        self.chat_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            font=("Segoe UI", 12),
            bg="#1f2937",
            fg="white",
            padx=15,
            pady=15,
            state=tk.DISABLED,
            height=10,
            relief=tk.FLAT
        )

        self.chat_area.pack(
            fill=tk.BOTH,
            expand=True,
            padx=20,
            pady=10
        )

        self.chat_area.tag_config(
            "user",
            foreground="#60a5fa",
            font=("Segoe UI", 12, "bold")
        )

        self.chat_area.tag_config(
            "bot",
            foreground="#34d399",
            font=("Segoe UI", 12, "bold")
        )

        # Sentiment analysis panel.
        self.sentiment_frame = tk.LabelFrame(
            self.root,
            text=" Contextual Sentiment Analysis ",
            font=("Segoe UI", 11, "bold"),
            bg="#1f2937",
            fg="#34d399",
            padx=12,
            pady=8
        )

        self.sentiment_frame.pack(
            fill=tk.X,
            padx=20,
            pady=5
        )

        self.sentiment_values = {}

        fields = [

            ("text_sentiment", "VADER sentiment"),

            ("compound_score", "Compound score"),

            ("final_sentiment", "Final sentiment"),

            ("emotion", "Detected emotion"),

            ("sarcasm", "Possible sarcasm"),

            ("serious", "Serious context"),

            ("emoji_interpretation", "User emojis"),

            ("response_emoji", "Response emoji"),

            ("emoji_appropriate", "Emoji appropriate"),

            ("emoji_reason", "Decision reason")

        ]

        for index, (key, label) in enumerate(fields):

            row = index // 2

            column = (index % 2) * 2

            tk.Label(
                self.sentiment_frame,
                text=label + ":",
                font=("Segoe UI", 10, "bold"),
                bg="#1f2937",
                fg="#9ca3af",
                anchor="w"
            ).grid(
                row=row,
                column=column,
                sticky="nw",
                padx=5,
                pady=4
            )

            value_label = tk.Label(
                self.sentiment_frame,
                text="N/A",
                font=("Segoe UI", 10),
                bg="#1f2937",
                fg="white",
                anchor="w",
                justify=tk.LEFT,
                wraplength=220
            )

            value_label.grid(
                row=row,
                column=column + 1,
                sticky="nw",
                padx=5,
                pady=4
            )

            self.sentiment_values[key] = value_label

        self.sentiment_frame.columnconfigure(
            1,
            weight=1
        )

        self.sentiment_frame.columnconfigure(
            3,
            weight=1
        )

        # Message input.
        input_frame = tk.Frame(
            self.root,
            bg="#111827"
        )

        input_frame.pack(
            fill=tk.X,
            padx=20,
            pady=10
        )

        self.message_entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg="#374151",
            fg="white",
            insertbackground="white",
            relief=tk.FLAT
        )

        self.message_entry.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            ipady=9,
            padx=(0, 10)
        )

        self.message_entry.bind(
            "<Return>",
            self.send_message
        )

        tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=7
        ).pack(side=tk.RIGHT)

        # Utility buttons.
        button_frame = tk.Frame(
            self.root,
            bg="#111827"
        )

        button_frame.pack(pady=(0, 12))

        self.create_button(
            button_frame,
            "History",
            lambda: self.execute_command("history")
        )

        self.create_button(
            button_frame,
            "Help",
            lambda: self.execute_command("help")
        )

        self.create_button(
            button_frame,
            "Last Message",
            lambda: self.execute_command(
                "what did i say last"
            )
        )

        self.create_button(
            button_frame,
            "Clear Screen",
            self.clear_screen
        )

        self.create_button(
            button_frame,
            "Exit",
            self.root.destroy
        )

        self.message_entry.focus_set()


    def create_button(self, parent, text, command):

        tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 10),
            bg="#374151",
            fg="white",
            activebackground="#4b5563",
            activeforeground="white",
            relief=tk.FLAT,
            padx=12,
            pady=6
        ).pack(
            side=tk.LEFT,
            padx=5
        )


    def display_message(self, sender, message):

        self.chat_area.configure(
            state=tk.NORMAL
        )

        tag = "user" if sender == "You" else "bot"

        self.chat_area.insert(
            tk.END,
            sender + ": ",
            tag
        )

        self.chat_area.insert(
            tk.END,
            message + "\n\n"
        )

        self.chat_area.configure(
            state=tk.DISABLED
        )

        self.chat_area.see(tk.END)


    def reset_sentiment_panel(self):

        for label in self.sentiment_values.values():

            label.configure(
                text="N/A",
                fg="#9ca3af"
            )


    def set_sentiment_value(
        self,
        key,
        value,
        color="white"
    ):

        self.sentiment_values[key].configure(
            text=value,
            fg=color
        )


    def get_sentiment_color(self, sentiment):

        colors = {

            "positive": "#34d399",

            "negative": "#f87171",

            "neutral": "#9ca3af",

            "mixed": "#fbbf24",

            "uncertain": "#fbbf24"

        }

        return colors.get(
            sentiment.lower(),
            "white"
        )


    def update_sentiment_panel(self):

        self.reset_sentiment_panel()

        context = self.bot.last_sentiment_result

        decision = self.bot.last_emoji_decision

        # Commands and predefined responses bypass
        # sentiment analysis.
        if context is None:

            return

        self.set_sentiment_value(
            "text_sentiment",
            context.text_sentiment.capitalize(),
            self.get_sentiment_color(
                context.text_sentiment
            )
        )

        self.set_sentiment_value(
            "compound_score",
            f"{context.compound_score:.4f}"
        )

        self.set_sentiment_value(
            "final_sentiment",
            context.final_sentiment.capitalize(),
            self.get_sentiment_color(
                context.final_sentiment
            )
        )

        self.set_sentiment_value(
            "emotion",
            context.emotion.replace(
                "_", " "
            ).title()
        )

        self.set_sentiment_value(
            "sarcasm",
            "Possible" if context.sarcasm_detected
            else "No",
            "#fbbf24" if context.sarcasm_detected
            else "#9ca3af"
        )

        self.set_sentiment_value(
            "serious",
            "Yes" if context.serious_context
            else "No",
            "#f87171" if context.serious_context
            else "#9ca3af"
        )

        if context.interpretations:

            interpretations = ", ".join(

                item.emoji
                + " -> "
                + item.meaning.replace(
                    "_", " "
                )

                for item in context.interpretations

            )

        else:

            interpretations = "None"

        self.set_sentiment_value(
            "emoji_interpretation",
            interpretations
        )

        if decision is not None:

            self.set_sentiment_value(
                "response_emoji",
                decision.selected_emoji or "None"
            )

            self.set_sentiment_value(
                "emoji_appropriate",
                "Yes" if decision.appropriate
                else "No",
                "#34d399" if decision.appropriate
                else "#9ca3af"
            )

            self.set_sentiment_value(
                "emoji_reason",
                decision.reason
            )

        else:

            self.set_sentiment_value(
                "emoji_reason",
                "Original chatbot response used."
            )


    def send_message(self, event=None):

        message = self.message_entry.get().strip()

        if not message:

            return

        self.message_entry.delete(
            0,
            tk.END
        )

        self.execute_command(message)


    def execute_command(self, message):

        self.display_message(
            "You",
            message
        )

        try:

            response = self.bot.get_response(
                message
            )

            self.display_message(
                "Bot",
                response
            )

            self.update_sentiment_panel()

            current = self.bot.get_personality()

            self.personality.set(
                current.capitalize()
            )

            if message.lower().strip() == "bye":

                self.root.after(
                    1500,
                    self.root.destroy
                )

        except Exception as error:

            self.reset_sentiment_panel()

            self.display_message(
                "Bot",
                f"An error occurred: {error}"
            )

        self.message_entry.focus_set()


    def switch_personality(self, event=None):

        selected = self.personality.get().lower()

        self.execute_command(
            "switch to " + selected
        )


    def clear_screen(self):

        self.chat_area.configure(
            state=tk.NORMAL
        )

        self.chat_area.delete(
            "1.0",
            tk.END
        )

        self.chat_area.configure(
            state=tk.DISABLED
        )

        self.reset_sentiment_panel()

        self.message_entry.focus_set()


if __name__ == "__main__":

    root = tk.Tk()

    app = ChatbotGUI(root)

    root.mainloop()
