# ================= EMOLAYER WHATSAPP STYLE CHAT UI v2 (GIF-STYLE EMOJI) =================
# Upgrade:
# - WhatsApp-style chat UI
# - REAL animated emoji reactions (GIF-like cycling)
# - Mixed emotion detection
# - Embedded animated bot messages inside chat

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

emoji_frames = {
    "happy": ["😄", "😁", "😆", "😊", "✨"],
    "sad": ["😢", "😭", "🥲", "💔"],
    "angry": ["😡", "🤬", "💢"],
    "funny": ["💀", "😂", "🤣", "🤡"],
    "tired": ["🫩", "😴", "😪", "🥱"],
    "fear": ["😱", "😨", "😰"],
    "neutral": ["😐", "🤔", "🫤"]
}

# ---------------- DETECT MULTI-EMOTION ----------------
def detect(text):
    text = text.lower()
    scores = {}

    for emotion, words in emotion_map.items():
        for w in words:
            if w in text:
                scores[emotion] = scores.get(emotion, 0) + 1

    if not scores:
        return ["neutral"]

    sorted_emotions = sorted(scores, key=scores.get, reverse=True)
    return sorted_emotions[:2]  # allow mixed emotions

# ---------------- CHAT SYSTEM ----------------
def add_user(msg):
    chat_box.config(state="normal")
    chat_box.insert(tk.END, f"You: {msg}\n", "user")
    chat_box.config(state="disabled")
    chat_box.yview(tk.END)

# animated bot message container
class AnimatedMessage:
    def __init__(self, emotions):
        self.emotions = emotions
        self.frames = []
        for e in emotions:
            self.frames += emoji_frames.get(e, emoji_frames["neutral"])

        self.index = 0

        self.label = tk.Label(chat_frame, text="", font=("Arial", 18), bg="#1e1e1e", fg="white")
        self.label.pack(anchor="w", pady=2)

        self.animate()

    def animate(self):
        self.label.config(text=self.frames[self.index])
        self.index = (self.index + 1) % len(self.frames)
        window.after(250, self.animate)

# ---------------- SEND ----------------
def send():
    text = entry.get()
    if not text.strip():
        return

    add_user(text)

    emotions = detect(text)

    AnimatedMessage(emotions)

    entry.delete(0, tk.END)

# ---------------- GUI ----------------
window = tk.Tk()
window.title("EmoLayer WhatsApp Style AI")
window.geometry("420x520")
window.configure(bg="#111")

chat_box = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=50,
    height=18,
    state="disabled",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
)
chat_box.pack(pady=10)

chat_box.tag_config("user", foreground="#00ffcc")

# frame for animated bot messages
chat_frame = tk.Frame(window, bg="#111")
chat_frame.pack(fill="both", expand=True)

entry = tk.Entry(window, font=("Arial", 14), width=30)
entry.pack(pady=5)

button = tk.Button(window, text="Send", command=send)
button.pack(pady=5)

window.bind('<Return>', lambda e: send())

window.mainloop()
