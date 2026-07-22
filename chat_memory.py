import json
import os


class ChatMemory:

    def __init__(self):

        self.history = []

    # ------------------------
    # Save Conversation
    # ------------------------

    def add(self, user, assistant):

        chat = {

            "user": user,

            "assistant": assistant

        }

        self.history.append(chat)

    # ------------------------
    # Get Entire History
    # ------------------------

    def get_history(self):

        return self.history

    # ------------------------
    # Clear History
    # ------------------------

    def clear(self):

        self.history.clear()

    # ------------------------
    # Save History to File
    # ------------------------

    def save(self, filename="logs/chat_history.json"):

        os.makedirs("logs", exist_ok=True)

        with open(filename, "w", encoding="utf-8") as file:

            json.dump(

                self.history,

                file,

                indent=4,

                ensure_ascii=False

            )

    # ------------------------
    # Load History
    # ------------------------

    def load(self, filename="logs/chat_history.json"):

        if os.path.exists(filename):

            with open(filename, "r", encoding="utf-8") as file:

                self.history = json.load(file)

