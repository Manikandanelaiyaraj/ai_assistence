import datetime
import webbrowser
import wikipedia

def ask_ai(prompt):
    prompt = prompt.lower()


    try:
        result = wikipedia.summary(prompt, sentences=4)
        return result
    except:
        pass

   
    if "time" in prompt:
        return "Current time is " + datetime.datetime.now().strftime("%H:%M")

    elif "youtube" in prompt:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    
    elif "hello" in prompt:
        return "Hello! I can give you detailed information."

    else:
        return "Sorry, I couldn't find detailed data."