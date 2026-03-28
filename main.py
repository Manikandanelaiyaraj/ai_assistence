from ai import ask_ai
from voice import speak, listen
from features import handle_command

print("🤖 AI Assistant Started (say 'exit' to stop)")

while True:
   
    user_input = listen()

    if user_input == "":
        continue

    if "exit" in user_input:
        speak("Goodbye!")
        break

    result = handle_command(user_input)

    if result:
        print("Assistant:", result)
        speak(result)
    else:
       
        reply = ask_ai(user_input)
        print("Assistant:", reply)
        speak(reply)