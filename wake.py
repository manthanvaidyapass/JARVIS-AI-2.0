import speech_recognition as sr


class WakeWord:

    def __init__(self):
        self.recognizer = sr.Recognizer()

    def wait_for_wake_word(self):
        with sr.Microphone() as source:
            print("🟢 Waiting for wake word...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio)
            text = text.lower()

            print("Heard:", text)

            if "jarvis" in text:
                return True

        except:
            pass

        return False