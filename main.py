from voice import VoiceManager
from gemini_chat import GeminiManager
from commands import CommandManager
from chat_memory import ChatMemory

from config import WAKE_WORD

# ==========================
# Create Objects
# ==========================

voice = VoiceManager()

gemini = GeminiManager()

commands = CommandManager()

memory = ChatMemory()

# Load Previous History
memory.load()

print("===== LUNA AI Assistant =====")

voice.speak_async("Hello! I am Luna.")

# ==========================
# Main Loop
# ==========================

while True:

    user_input = voice.listen()

    if user_input == "":
        continue

    # ------------------------
    # Exit
    # ------------------------

    if user_input in ["exit", "quit", "bye"]:

        voice.speak_async("Goodbye!")

        memory.save()

        break

    # ------------------------
    # Wake Word
    # ------------------------

    if WAKE_WORD not in user_input:

        continue

    command = user_input.replace(WAKE_WORD, "").strip()

    if command == "":

        voice.speak_async("Yes, I am listening.")

        command = voice.listen()

        if command == "":

            continue

    # ------------------------
    # Execute Desktop Commands
    # ------------------------

    result = commands.execute(command)

    if result:

        print("Luna:", result)

        voice.speak_async(result)

        memory.add(command, result)
        memory.save()

        continue

    # ------------------------
    # Ask Gemini
    # ------------------------

    try:

        answer = gemini.ask(command)

        print("Luna:", answer)

        voice.speak_async(answer)

        memory.add(command, answer)
        memory.save()

    except Exception as e:

        print("Error:", e)

        voice.speak_async("Something went wrong.")