import os
import speech_recognition as sr
import pyttsx3
from dotenv import load_dotenv
from google import genai
import webbrowser
from datetime import datetime

# ==========================
# Load API Key
# ==========================
load_dotenv()

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Create Chat Session (Gemini remembers conversation)
chat = client.chats.create(
    model="gemini-2.5-flash"
)

# Our own conversation history
conversation = []

# Wake word
WAKE_WORD = "luna"

# ==========================
# Text To Speech
# ==========================


def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.say(text)
    engine.runAndWait()

# ==========================
# Speech Recognition
# ==========================

recognizer = sr.Recognizer()

def listen():
    """Listen to user's voice and convert it to text."""

    with sr.Microphone() as source:

        print("\nListening...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

            text = recognizer.recognize_google(audio)

            print("You:", text)

            return text.lower()

        except sr.WaitTimeoutError:
            return ""

        except sr.UnknownValueError:
            print("Sorry, I couldn't understand you.")
            return ""

        except sr.RequestError:
            print("Speech Recognition Service Unavailable.")
            return ""

def execute_command(command):

    command = command.lower()

    # ------------------------
    # Websites
    # ------------------------

    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
        return True

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
        return True

    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://github.com")
        return True

    elif "open linkedin" in command:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
        return True

    elif "open chat gpt" in command:
        speak("Opening Chat GPT")
        webbrowser.open("https://chat.openai.com")
        return True

    # ------------------------
    # Google Search
    # ------------------------

    elif command.startswith("search google for"):

        query = command.replace("search google for", "").strip()

        speak(f"Searching Google for {query}")

        webbrowser.open(f"https://www.google.com/search?q={query}")

        return True

    # ------------------------
    # YouTube Search
    # ------------------------

    elif command.startswith("search youtube for"):

        query = command.replace("search youtube for", "").strip()

        speak(f"Searching YouTube for {query}")

        webbrowser.open(
            f"https://www.youtube.com/results?search_query={query}"
        )

        return True

    # ------------------------
    # Windows Apps
    # ------------------------

    elif "open calculator" in command:

        speak("Opening Calculator")

        os.system("calc")

        return True

    elif "open notepad" in command:

        speak("Opening Notepad")

        os.system("notepad")

        return True

    elif "open paint" in command:

        speak("Opening Paint")

        os.system("mspaint")

        return True

    elif "open command prompt" in command:

        speak("Opening Command Prompt")

        os.system("start cmd")

        return True

    # ------------------------
    # Folders
    # ------------------------

    elif "open downloads" in command:

        speak("Opening Downloads")

        os.startfile(os.path.join(os.path.expanduser("~"), "Downloads"))

        return True

    elif "open documents" in command:

        speak("Opening Documents")

        os.startfile(os.path.join(os.path.expanduser("~"), "Documents"))

        return True

    elif "open desktop" in command:

        speak("Opening Desktop")

        os.startfile(os.path.join(os.path.expanduser("~"), "Desktop"))

        return True

    elif "open pictures" in command:

        speak("Opening Pictures")

        os.startfile(os.path.join(os.path.expanduser("~"), "Pictures"))

        return True

    # ------------------------
    # Time
    # ------------------------

    elif "time" in command:

        current_time = datetime.now().strftime("%I:%M %p")

        print(current_time)

        speak(f"The time is {current_time}")

        return True

    # ------------------------
    # Date
    # ------------------------

    elif "date" in command:

        today = datetime.now().strftime("%d %B %Y")

        print(today)

        speak(f"Today is {today}")

        return True

    return False

print("===== LUNA AI Assistant =====")
print("Say 'Hey Luna' followed by your question.")

speak("Hello! I am Luna.")

while True:

    user_input = listen()

    if user_input == "":
        continue

    # Exit command
    if user_input in ["exit", "quit", "bye"]:
        print("Luna: Goodbye!")
        speak("Goodbye! Have a nice day.")
        break

    # Ignore if wake word is missing
    if WAKE_WORD not in user_input:
        print("Waiting for wake word...")
        continue

    # Remove wake word
    command = user_input.replace(WAKE_WORD, "").strip()

    # If only wake word is spoken
    if command == "":
        speak("Yes, I'm listening.")

        command = listen()

        if command == "":
            continue

    try:

        # First check if it is a system command
        if execute_command(command):
            continue

        # Otherwise ask Gemini
        response = chat.send_message(command)

        bot_response = response.text

        conversation.append({
            "user": command,
            "bot": bot_response
        })

        print("\nLuna:", bot_response)

        speak(bot_response)
    except Exception as e:

        print("Error:", e)


