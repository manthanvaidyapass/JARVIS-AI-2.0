from core.ai import JarvisAI
from core.voice import VoiceAssistant
from core.wake import WakeWord


def main():
    voice = VoiceAssistant()
    wake = WakeWord()

    jarvis = JarvisAI(voice)

    while True:

        if wake.wait_for_wake_word():

            voice.speak("Yes Manthan, I am listening.")

            while True:

                command = voice.listen()

                if command in ["sleep", "stop listening"]:
                    voice.speak("Going to sleep mode.")
                    break

                if command in ["exit", "quit", "bye"]:
                    voice.speak("Goodbye Manthan.")
                    return

                if command:
                    response = jarvis.process(command)
                    voice.speak(response)

    while True:
        command = voice.listen()

        if command in ["exit", "quit", "bye"]:
            voice.speak("Goodbye! Have a great day.")
            break

        if command:
            response = jarvis.process(command)
            voice.speak(response)


if __name__ == "__main__":
    main()