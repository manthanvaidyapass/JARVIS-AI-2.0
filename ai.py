from core.commands import execute
from core.brain import AIBrain


class JarvisAI:

    def __init__(self, voice):
        self.name = "JARVIS AI 2.0"
        self.voice = voice
        self.brain = AIBrain()

    def greet(self):
        self.voice.speak(
            "Hello Manthan. I am Jarvis AI 2.0. Systems are online and ready."
        )

    def process(self, command):

        command = command.lower()

        # First check system commands
        response = execute(command)

        if response:
            return response

        # Then use AI brain
        return self.brain.think(command)