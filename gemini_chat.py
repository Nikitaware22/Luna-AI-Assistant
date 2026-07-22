import os
from dotenv import load_dotenv
from google import genai
from config import MODEL_NAME

# ==========================
# Load Environment Variables
# ==========================

load_dotenv()

# ==========================
# Gemini Manager
# ==========================

class GeminiManager:

    def __init__(self):

        # Create Gemini Client
        self.client = genai.Client(
            api_key=os.getenv("GOOGLE_API_KEY")
        )

        # Create Chat Session
        self.chat = self.client.chats.create(
            model=MODEL_NAME
        )

    # ------------------------
    # Ask Gemini
    # ------------------------

    def ask(self, message):

        response = self.chat.send_message(message)

        return response.text