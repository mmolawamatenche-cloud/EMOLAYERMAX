# ================= EMOLAYER WHATSAPP STYLE CHAT UI v4 (DYNAMIC AI EMOJI AVATAR) =================
# Upgrade:
# - Fully dynamic emoji AI face (eyes + mouth animation)
# - Emotion-driven facial expressions
# - Yellow emoji avatar (real emoji-style face recreated with shapes)
# - Mixed emotion system still active

import tkinter as tk
from tkinter import scrolledtext
import math
import random

# ---------------- EMOTION ENGINE ----------------
emotion_map = {
    "happy": ["happy", "love", "great", "good", "amazing"],
    "sad": ["sad", "cry", "hurt", "pain"],
    "angry": ["angry", "hate", "annoy"],
    "funny": ["lol", "haha", "funny"],
    "tired": ["tired", "sleepy", "exhausted"],
    "fear": ["scared", "afraid", "panic"]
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
        return ["neutral"]

    sorted_emotions = sorted(scores, key=scores.get, reverse=True)
    return sorted_emotions[:2]

# ---------------- GUI ----------------
window = tk.Tk()
window.title("EmoLayer Dynamic AI Avatar")
window.geometry("460x650")
window.configure(bg="#111")

# chat
chat_box = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=55,
    height=14,
    state="disabled",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
)
chat_box.pack(pady=10)

# ---------------- AVATAR CANVAS ----------------
canvas = tk.Canvas(window, width=420, height=220, bg="#111", highlightthickness=0)
canvas.pack()

# yellow face
face = canvas.create_oval(80, 20, 340, 200, fill="#FFD700", outline="")

# eyes
left_eye = canvas.create_oval(150, 80, 170, 100, fill="black")
right_eye = canvas.create_oval(250, 80, 270, 100, fill="black")

# mouth
mouth = canvas.create_arc(170, 120, 250, 170, start=180, extent=180, style=tk.CHORD, fill="black")

# ---------------- EMOTION STATE ----------------
current_emotion = "neutral"

# ---------------- FACE ANIMATION ----------------
def update_face():
    global current_emotion

    # HAPPY FACE
    if current_emotion == "happy":
        canvas.itemconfig(mouth, start=180, extent=180, fill="black")
        canvas.coords(left_eye, 150, 85, 170, 105)
        canvas.coords(right_eye, 250, 85, 270, 105)

    # SAD FACE
    elif current_emotion == "sad":
        canvas.itemconfig(mouth, start=0, extent=180, fill="black")
        canvas.coords(left_eye, 150, 85, 170, 105)
        canvas.coords(right_eye, 250, 85, 270, 105)

    # ANGRY FACE
    elif current_emotion == "angry":
        canvas.itemconfig(mouth, start=0, extent=180, fill="black")
        canvas.coords(left_eye, 150, 85, 170, 95)
        canvas.coords(right_eye, 250, 85, 270, 95)

    # TIRED FACE
    elif current_emotion == "tired":
        canvas.itemconfig(mouth, start=180, extent=180, fill="black")
        canvas.coords(left_eye, 150, 90, 170, 95)
        canvas.coords(right_eye, 250, 90, 270, 95)

    # FEAR FACE
    elif current_emotion == "fear":
        canvas.itemconfig(mouth, start=0, extent=360, fill="black")
        canvas.coords(left_eye, 145, 78, 175, 108)
        canvas.coords(right_eye, 245, 78, 275, 108)

    # NEUTRAL
    else:
        canvas.itemconfig(mouth, start=180, extent=180, fill="black")
        canvas.coords(left_eye, 150, 80, 170, 100)
        canvas.coords(right_eye, 250, 80, 270, 100)

    window.after(200, update_face)

# ---------------- CHAT FUNCTIONS ----------------
def add_user(msg):
    chat_box.config(state="normal")
    chat_box.insert(tk.END, f"You: {msg}\n")
    chat_box.config(state="disabled")
    chat_box.yview(tk.END)

def add_bot(emotions):
    global current_emotion

    current_emotion = emotions[0]

    chat_box.config(state="normal")
    chat_box.insert(tk.END, f"EmoLayer AI: {' + '.join(emotions)}\n")
    chat_box.config(state="disabled")
    chat_box.yview(tk.END)

# ---------------- SEND ----------------
def send():
    text = entry.get()
    if not text.strip():
        return

    add_user(text)

    emotions = detect(text)

    add_bot(emotions)

    entry.delete(0, tk.END)

# ---------------- INPUT ----------------
entry = tk.Entry(window, font=("Arial", 14), width=30)
entry.pack(pady=5)

button = tk.Button(window, text="Send", command=send)
button.pack(pady=5)

window.bind('<Return>', lambda e: send())

# start animation loop
update_face()

window.mainloop()
