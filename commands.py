import datetime
import webbrowser
import os


def execute(command):

    command = command.lower()

    if "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The time is {current_time}"

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        return f"Today's date is {today}"

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif "open vs code" in command or "open code" in command:
        os.startfile("code")
        return "Opening Visual Studio Code"

    else:
        return None