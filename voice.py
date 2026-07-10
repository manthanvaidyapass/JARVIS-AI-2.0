import speech_recognition as sr
import pyttsx3


class VoiceAssistant:

    def __init__(self):
        self.recognizer = sr.Recognizer()


    def speak(self, text):
        import pyttsx3

        print("JARVIS:", text)

        engine = pyttsx3.init()
        engine.setProperty("rate", 170)

        engine.say(text)
        engine.runAndWait()
        engine.stop()


    def listen(self):
        with sr.Microphone() as source:
            print("🎤 Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = self.recognizer.listen(source)

        try:
            command = self.recognizer.recognize_google(audio)
            print("You:", command)
            return command.lower()

        except sr.UnknownValueError:
            return ""

        except sr.RequestError:
            return ""