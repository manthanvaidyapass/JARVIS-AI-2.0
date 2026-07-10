from core.config import AI_PROVIDER


class AIBrain:

    def __init__(self):
        self.provider = AI_PROVIDER

    def think(self, message):

        message = message.lower()

        if "hello" in message:
            return "Hello Manthan. How can I assist you?"

        elif "who are you" in message:
            return "I am JARVIS AI 2.0, your personal assistant."

        else:
            return "I am still learning. My advanced AI brain will be connected soon."