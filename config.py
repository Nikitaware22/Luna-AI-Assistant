"""
Luna AI Configuration File
--------------------------
All project settings are stored here.
"""

# ==========================
# Gemini
# ==========================

MODEL_NAME = "gemini-2.5-flash"

# ==========================
# Wake Word
# ==========================

WAKE_WORD = "luna"

# ==========================
# Voice Settings
# ==========================

VOICE_RATE = 220  # speed of speaking

VOICE_VOLUME = 1.0

# ==========================
# Speech Recognition
# ==========================
AMBIENT_DURATION = 1 #analysis background voice for 1 second

LISTEN_TIMEOUT = 5 #wait for speaking 

PHRASE_TIME_LIMIT = 8 #listen for 8 sec



# ==========================
# Assistant
# ==========================

ASSISTANT_NAME = "Luna"

VERSION = "1.0"