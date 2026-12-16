
import tkinter as tk
from tkinter import scrolledtext, ttk

from chatbot import Chatbot
from strategy import FormalStrategy, InformalStrategy


class ChatbotGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Design Pattern Chatbot")
        self.root.geometry("750x650")
        self.root.minsize(500, 450)
        self.root.configure(bg="#111827")

        # Existing chatbot engine
        self.bot = Chatbot(FormalStrategy())

        self.personality = tk.StringVar(value="Formal")

        self.create_widgets()

        self.display_message(
            "Bot",
            "Welcome! Select a personality and start chatting."
        )

    def create_widgets(self):

        # Header
        header = tk.Label(
            self.root,
            text="Design Pattern Chatbot",
            font=("Segoe UI", 20, "bold"),
            bg="#111827",
            fg="#ffffff"
        )

        header.pack(pady=(20, 5))

        subtitle = tk.Label(
            self.root,
            text="Tone and Formatting Skill Enabled",
            font=("Segoe UI", 10),
            bg="#111827",
            fg="#9ca3af"
        )

        subtitle.pack(pady=(0, 15))

        # Personality selection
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
        ).pack(side=tk.LEFT, padx=10)

        self.personality_selector = ttk.Combobox(
            personality_frame,
            textvariable=self.personality,
            values=["Formal", "Informal"],
            state="readonly",
            width=15
        )

        self.personality_selector.pack(side=tk.LEFT)

        self.personality_selector.bind(
            "<<ComboboxSelected>>",
            self.switch_personality
        )

        # Conversation area
        self.chat_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            font=("Segoe UI", 12),
            bg="#1f2937",
            fg="#ffffff",
            insertbackground="white",
            padx=15,
            pady=15,
            relief=tk.FLAT,
            state=tk.DISABLED
        )

        self.chat_area.pack(
            padx=20,
            pady=15,
            fill=tk.BOTH,
            expand=True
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

        # Input area
        input_frame = tk.Frame(
            self.root,
            bg="#111827"
        )

        input_frame.pack(
            padx=20,
            pady=5,
            fill=tk.X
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
            ipady=10,
            padx=(0, 10)
        )

        self.message_entry.bind(
            "<Return>",
            self.send_message
        )

        send_button = tk.Button(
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
            pady=8,
            cursor="hand2"
        )

        send_button.pack(side=tk.RIGHT)

        # Utility buttons
        button_frame = tk.Frame(
            self.root,
            bg="#111827"
        )

        button_frame.pack(pady=15)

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

        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 10),
            bg="#374151",
            fg="white",
            activebackground="#4b5563",
            activeforeground="white",
            relief=tk.FLAT,
            padx=15,
            pady=7,
            cursor="hand2"
        )

        button.pack(side=tk.LEFT, padx=5)

    def display_message(self, sender, message):

        self.chat_area.configure(state=tk.NORMAL)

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

        self.chat_area.configure(state=tk.DISABLED)

        self.chat_area.see(tk.END)

    def send_message(self, event=None):

        message = self.message_entry.get().strip()

        if not message:
            return

        self.message_entry.delete(0, tk.END)

        self.execute_command(message)

    def execute_command(self, message):

        self.display_message("You", message)

        try:

            response = self.bot.get_response(message)

            self.display_message("Bot", response)

            # Synchronize the personality selector
            current = self.bot.get_personality()

            self.personality.set(current.capitalize())

            if message.lower().strip() == "bye":
                self.root.after(1500, self.root.destroy)

        except Exception as error:

            self.display_message(
                "Bot",
                f"An error occurred: {error}"
            )

    def switch_personality(self, event=None):

        selected = self.personality.get().lower()

        self.execute_command(
            "switch to " + selected
        )

    def clear_screen(self):

        self.chat_area.configure(state=tk.NORMAL)

        self.chat_area.delete("1.0", tk.END)

        self.chat_area.configure(state=tk.DISABLED)

        self.message_entry.focus_set()


if __name__ == "__main__":

    root = tk.Tk()

    app = ChatbotGUI(root)

    root.mainloop()
