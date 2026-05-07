# ================= EMOLAYER EMOJI BRAIN (GLOW + CUSTOM SLANG TRIGGERS FIXED) =================
# Upgrade:
# - Fixed syntax errors
# - Clean emotion + transition system
# - Custom slang detection
# - Emoji glow reaction system

import tkinter as tk
from tkinter import scrolledtext

# ---------------- EMOTION DETECTION ----------------

emotion_map = {
    "happy": ["happy", "good", "great", "love"],
    "funny": ["lol", "haha", "funny"],
    "angry": ["angry", "mad", "annoy"],
    "pissed": ["pissed", "rage", "furious"],
    "sad": ["sad", "cry", "hurt"],
    "love": ["love", "kiss", "heart"],
    "neutral": ["okay","fine","meh"]
}

# ---------------- CUSTOM SLANG TRIGGERS ----------------

special_triggers = {
    "you blown my mind": ["😄", "🥹", "🤯"],
    "you blow my mind": ["😄", "🥹", "🤯"],
    "blown my mind": ["😄", "🥹", "🤯"]
}

# ---------------- EMOJI TRANSITIONS ----------------

transition_map = {
    "happy": ["😐", "🙂", "😊", "😄", "😁", "😂", "😭"],
    "funny": ["😐", "🙂", "😄", "😂", "🤣"],
    "angry": ["😐", "😠", "😡", "💢"],
    "pissed": ["😀", "😐", "😤", "🤬", "💥"],
    "sad": ["😐", "😞", "😢", "😭", "💔"],
    "love": ["😐", "😊", "😍", "😘", "❤️"],
    "neutral": ["😐", "🫩"]
}

# ---------------- GLOW COLORS ----------------

glow_map = {
    "happy": "#FFD700",
    "funny": "#FFEB3B",
    "angry": "#FF3B3B",
    "pissed": "#B80000",
    "sad": "#4A6CFF",
    "love": "#FF69B4",
    "neutral": "#2A2A2A",
    "special": "#FF7EE2"
}

# ---------------- DETECT EMOTION ----------------

def detect(text):
    text = text.lower()

    # CHECK SPECIAL SLANG FIRST
    for phrase, emojis in special_triggers.items():
        if phrase in text:
            return "special", emojis

    scores = {}

    for emo, words in emotion_map.items():
        for w in words:
            if w in text:
                scores[emo] = scores.get(emo, 0) + 1

    if not scores:
        return "neutral", ["😐"]

    emotion = max(scores, key=scores.get)
    return emotion, transition_map.get(emotion, ["😐"])

# ---------------- GUI ----------------

window = tk.Tk()
window.title("EmoLayer Emoji Brain (Fixed Edition)")
window.geometry("420x520")
window.configure(bg="#111")

chat = scrolledtext.ScrolledText(window, height=8, state="disabled", bg="#1e1e1e", fg="white")
chat.pack(pady=10)

canvas = tk.Canvas(window, width=300, height=300, bg="#111", highlightthickness=0)
canvas.pack()

circle = canvas.create_oval(50, 50, 250, 250, fill="#FFD700", outline="")
emoji_text = canvas.create_text(150, 150, text="😐", font=("Segoe UI Emoji", 80))

# ---------------- STATE ----------------

frames = ["😐"]
frame_i = 0
current_emotion = "neutral"

# ---------------- ANIMATION ----------------

def animate():
    global frame_i

    emoji = frames[frame_i % len(frames)]
    color = glow_map.get(current_emotion, "#2A2A2A")

    canvas.itemconfig(emoji_text, text=emoji)
    canvas.itemconfig(circle, fill=color)

    frame_i += 1
    window.after(250, animate)

# ---------------- SEND ----------------

def send():
    global frames, frame_i, current_emotion

    text = entry.get()
    if not text.strip():
        return

    chat.config(state="normal")
    chat.insert(tk.END, f"You: {text}\n")

    current_emotion, frames = detect(text)
    frame_i = 0

    chat.insert(tk.END, f"EmoLayer: {current_emotion}\n\n")

    chat.config(state="disabled")
    chat.yview(tk.END)

    entry.delete(0, tk.END)

# ---------------- INPUT ----------------

entry = tk.Entry(window, font=("Arial", 14))
entry.pack(pady=5)

btn = tk.Button(window, text="Send", command=send)
btn.pack()

window.bind('<Return>', lambda e: send())

animate()
window.mainloop()
