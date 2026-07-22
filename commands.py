import webbrowser
import os
import subprocess


class CommandManager:

    def __init__(self):
        pass

    def execute(self, command):

        command = command.lower()

        if "open youtube" in command:

            webbrowser.open("https://www.youtube.com")

            return "Opening YouTube."

        elif "open google" in command:

            webbrowser.open("https://www.google.com")

            return "Opening Google."

        elif "open chatgpt" in command:

            webbrowser.open("https://chat.openai.com")

            return "Opening ChatGPT."

        elif "open github" in command:

            webbrowser.open("https://github.com")

            return "Opening GitHub."

        elif "open downloads" in command:

            path = os.path.join(os.path.expanduser("~"), "Downloads")

            os.startfile(path)

            return "Opening Downloads."

        elif "open desktop" in command:

            path = os.path.join(os.path.expanduser("~"), "Desktop")

            os.startfile(path)

            return "Opening Desktop."

        elif "open documents" in command:

            path = os.path.join(os.path.expanduser("~"), "Documents")

            os.startfile(path)

            return "Opening Documents."

        elif "calculator" in command:

            subprocess.Popen("calc.exe")

            return "Opening Calculator."

        elif "paint" in command:

            subprocess.Popen("mspaint.exe")

            return "Opening Paint."

        elif "notepad" in command:

            subprocess.Popen("notepad.exe")

            return "Opening Notepad."

        elif "open code" in command or "open vscode" in command:

            subprocess.Popen("code")

            return "Opening Visual Studio Code."

        elif command.startswith("search google for"):

            query = command.replace("search google for", "").strip()

            webbrowser.open(
                f"https://www.google.com/search?q={query}"
            )

            return f"Searching Google for {query}"

        elif command.startswith("search youtube for"):

            query = command.replace("search youtube for", "").strip()

            webbrowser.open(
                f"https://www.youtube.com/results?search_query={query}"
            )

            return f"Searching YouTube for {query}"

        return None