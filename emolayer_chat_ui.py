# ================= EMOLAYER WHATSAPP STYLE CHAT UI =================
# Features:
# - Chat bubble interface (WhatsApp style)
# - Emotion detection (core EmoLayer engine)
# - Emoji reaction output
# - Scrollable chat window
# - Simple, single-file Tkinter app

import tkinter as tk
from tkinter import scrolledtext

# ---------------- EMOTION ENGINE ----------------
emotion_map = {
    "happy": ["happy", "love", "great", "good", "amazing"],
    "sad": ["sad", "cry", "hurt", "pain"],
    "angry": ["angry", "hate", "annoy"],
    "funny": ["lol", "haha", "funny"],
    "tired": ["tired", "sleepy", "exhausted"],
    "fear": ["scared", "afraid", "panic"]
}

emoji_map = {
    "happy": "😄",
    "sad": "😢",
    "angry": "😡",
    "funny": "💀",
    "tired": "🫩",
    "fear": "😱",
    "neutral": "😐"
}

# ---------------- DETECT EMOTION ----------------
def detect(text):
    text = text.lower()
    scores = {}

    for emotion, words in emotion_map.items():
        for w in words:
            if w in text:
                scores[emotion] = scores.get(emotion, 0) + 1

    if not scores:
        return "neutral"

    return max(scores, key=scores.get)

# ---------------- GUI FUNCTIONS ----------------
def add_message(sender, message):
    chat_box.config(state="normal")

    if sender == "user":
        chat_box.insert(tk.END, f"You: {message}\n", "user")
    else:
        chat_box.insert(tk.END, f"EmoLayer: {message}\n", "bot")

    chat_box.config(state="disabled")
    chat_box.yview(tk.END)

# ---------------- SEND MESSAGE ----------------
def send():
    user_text = entry.get()
    if not user_text.strip():
        return

    add_message("user", user_text)

    emotion = detect(user_text)
    emoji = emoji_map[emotion]

    response = f"{emoji} detected emotion → {emotion}"

    add_message("bot", response)

    entry.delete(0, tk.END)

# ---------------- WINDOW ----------------
window = tk.Tk()
window.title("EmoLayer Chat UI")
window.geometry("420x500")
window.configure(bg="#111")

# Chat box
chat_box = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=50,
    height=20,
    state="disabled",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
)
chat_box.pack(pady=10)

# Tags (styling)
chat_box.tag_config("user", foreground="#00ffcc")
chat_box.tag_config("bot", foreground="#ffcc00")

# Entry field
entry = tk.Entry(window, font=("Arial", 14), width=30)
entry.pack(pady=5)

# Send button
button = tk.Button(window, text="Send", command=send)
button.pack(pady=5)

# Enter key support
window.bind('<Return>', lambda event: send())

window.mainloop()
