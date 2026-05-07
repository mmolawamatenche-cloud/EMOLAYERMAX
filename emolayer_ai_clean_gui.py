import tkinter as tk
from tkinter import scrolledtext

print("Starting EmoLayer...")

window = tk.Tk()
window.title("EmoLayer AI Clean GUI")
window.geometry("420x550")
window.configure(bg="#111")

chat = scrolledtext.ScrolledText(window, state="disabled")
chat.pack(fill="both", expand=True)

emoji_label = tk.Label(window, text="😐", font=("Segoe UI Emoji", 60), bg="#111", fg="white")
emoji_label.pack()

entry = tk.Entry(window, font=("Arial", 14))
entry.pack(fill="x", padx=10, pady=5)

def send():
    text = entry.get()
    chat.config(state="normal")
    chat.insert("end", "You: " + text + "\n")
    chat.insert("end", "EmoLayer: 😐 (test working)\n\n")
    chat.config(state="disabled")
    entry.delete(0, "end")

btn = tk.Button(window, text="Send", command=send)
btn.pack()

print("GUI launching...")

window.mainloop()