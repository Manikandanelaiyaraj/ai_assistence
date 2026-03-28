import tkinter as tk
import itertools
import threading
from voice import listen, speak
from ai import ask_ai


root = tk.Tk()
root.title("AI Assistant")
root.geometry("600x500")
root.configure(bg="black")

title = tk.Label(root, text="AI ASSISTANT", font=("Arial", 24, "bold"), fg="cyan", bg="black")
title.pack(pady=10)

output = tk.Text(root, height=20, width=70, bg="black", fg="white")
output.pack(pady=10)


wave_label = tk.Label(root, text="", font=("Arial", 20), fg="cyan", bg="black")
wave_label.pack()

waves = itertools.cycle(["🌊", "🌊🌊", "🌊🌊🌊"])

def animate_wave():
    wave_label.config(text=next(waves))
    root.after(300, animate_wave)

animate_wave()


def type_text(text):
    for char in text:
        output.insert(tk.END, char)
        output.update()
        output.after(10)


def auto_listen():
    while True:
        try:
            output.insert(tk.END, "🎤 Listening...\n")
            root.update()

            user = listen()

            if not user:
                continue

            output.insert(tk.END, f"You: {user}\n")

            if "exit" in user:
                speak("Goodbye")
                root.quit()
                break

            reply = ask_ai(user)

            output.insert(tk.END, "Assistant: ")
            type_text(reply)
            output.insert(tk.END, "\n\n")

            speak(reply)

        except Exception as e:
            output.insert(tk.END, f"ERROR: {e}\n\n")


threading.Thread(target=auto_listen, daemon=True).start()

root.mainloop()