import threading  
import pyttsx3
import speech_recognition as sr

from config import (
    VOICE_RATE,
    VOICE_VOLUME,
    LISTEN_TIMEOUT,
    PHRASE_TIME_LIMIT,
    AMBIENT_DURATION
)


class VoiceManager:

    def __init__(self):

        self.recognizer = sr.Recognizer()

    # ==========================
    # Speak
    # ==========================

    def speak(self, text):

        engine = pyttsx3.init()

        engine.setProperty("rate", VOICE_RATE)
        engine.setProperty("volume", VOICE_VOLUME)

        engine.say(text)

        engine.runAndWait()

        engine.stop()

    # ==========================
    # Speak Async
    # ==========================

    def speak_async(self, text):

        thread = threading.Thread(
            target=self.speak,
            args=(text,),
            daemon=True
        )

        thread.start()

    # ==========================
    # Listen
    # ==========================

    def listen(self):

        with sr.Microphone() as source:

            print("\nListening...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=AMBIENT_DURATION
            )

            try:

                audio = self.recognizer.listen(
                    source,
                    timeout=LISTEN_TIMEOUT,
                    phrase_time_limit=PHRASE_TIME_LIMIT
                )

                text = self.recognizer.recognize_google(audio)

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