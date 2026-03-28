import webbrowser
import datetime
import os

def handle_command(command):
    if "youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    elif "google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    elif "time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        return f"Current time is {now}"

    elif "notepad" in command:
        os.system("notepad")
        return "Opening Notepad"

    return None