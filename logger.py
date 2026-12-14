from singleton import Singleton
class Logger(Singleton):
    def log(self, message):
        with open(
            "chatbot.log",
            "a",
            encoding="utf-8"
        ) as file:
            file.write(message + "\n")
