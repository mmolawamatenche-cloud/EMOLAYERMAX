# ================= EMOLAYER EMOJI BRAIN (ANIMATED TEARS EDITION) =================
# Upgrade:
# - Yellow face core
# - Blue tears that FALL (animated drops)
# - Emotion-based emoji transitions
# - Improved visual realism

import tkinter as tk
from tkinter import scrolledtext
import random

# ---------------- EMOTION DETECTION ----------------

emotion_map = {
    "happy": ["happy", "good", "great", "love"],
    "funny": ["lol", "haha", "funny"],
    "angry": ["angry", "mad", "annoy"],
    "pissed": ["pissed", "rage", "furious"],
    "sad": ["sad", "cry", "hurt"],
    "love": ["love", "kiss", "heart"],
    "neutral": []
}

# ---------------- EMOJI TRANSITIONS ----------------

transition_map = {
    "happy": ["😐", "🙂", "😊", "😄", "😁", "😂"],
    "funny": ["😐", "🙂", "😄", "😂", "🤣"],
    "angry": ["😐", "😠", "😡", "💢"],
    "pissed": ["😀", "😐", "😤", "🤬", "💥"],
    "sad": ["😐", "😞", "😢", "😭", "💔"],
    "love": ["😐", "😊", "😍", "😘", "❤️"],
    "neutral": ["😐"]
}

# ---------------- COLOR SYSTEM ----------------

face_color = "#FFD700"  # ALWAYS YELLOW FACE

glow_map = {
    "happy": "#FFE066",
    "funny": "#FFEB3B",
    "angry": "#FF3B3B",
    "pissed": "#B80000",
    "sad": "#1E90FF",
    "love": "#FF69B4",
    "neutral": "#FFD700"
}

# ---------------- DETECT ----------------

def detect(text):
    text = text.lower()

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
window.title("EmoLayer Emoji Brain (Falling Tears Edition)")
window.geometry("420x520")
window.configure(bg="#111")

chat = scrolledtext.ScrolledText(window, height=8, state="disabled", bg="#1e1e1e", fg="white")
chat.pack(pady=10)

canvas = tk.Canvas(window, width=300, height=300, bg="#111", highlightthickness=0)
canvas.pack()

# FACE
circle = canvas.create_oval(50, 50, 250, 250, fill=face_color, outline="")
emoji_text = canvas.create_text(150, 150, text="😐", font=("Segoe UI Emoji", 80))

# ---------------- TEARS (ANIMATED DROPS) ----------------
tears = []


def create_tear():
    x = random.randint(120, 180)
    tear = canvas.create_oval(x, 170, x+6, 176, fill="#1E90FF", outline="")
    tears.append(tear)


def animate_tears():
    for tear in tears:
        canvas.move(tear, 0, 5)
        pos = canvas.coords(tear)
        if pos[1] > 300:
            canvas.delete(tear)
            tears.remove(tear)
    window.after(80, animate_tears)

# ---------------- STATE ----------------

frames = ["😐"]
frame_i = 0
current_emotion = "neutral"

# ---------------- ANIMATION ----------------

def animate():
    global frame_i

    emoji = frames[frame_i % len(frames)]

    canvas.itemconfig(emoji_text, text=emoji)
    canvas.itemconfig(circle, fill=face_color)

    # TEARS ONLY WHEN SAD
    if current_emotion == "sad":
        if random.random() < 0.2:
            create_tear()
    
    frame_i += 1
    window.after(200, animate)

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
animate_tears()
window.mainloop()
