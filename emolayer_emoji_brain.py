import tkinter as tk
from tkinter import scrolledtext

# ---------------- EMOTION KEYWORDS ----------------

emotion_map = {
    "happy": ["happy","love","good","great"],
    "angry": ["angry","mad","annoy"],
    "pissed": ["pissed","furious","rage"],
    "sad": ["sad","hurt","cry"],
    "funny": ["lol","haha","funny"]
}

# ---------------- EMOJI TRANSITIONS ----------------

transition_map = {
    "happy": ["😐","🙂","😊","😄","😁","🥳","✨"],
    "funny": ["😐","🙂","😄","😂","🤣"],
    "angry": ["😁","😐","😠","😡","💢"],
    "pissed": ["😀","😐","😤","😠","🤬","💥"],
    "sad": ["😐","😞","😢","😭","💔"],
    "neutral": ["😐"]
}

# ---------------- DETECT EMOTION ----------------

def detect(text):
    text = text.lower()
    scores = {}

    for emo, words in emotion_map.items():
        for w in words:
            if w in text:
                scores[emo] = scores.get(emo, 0) + 1

    if not scores:
        return "neutral"

    return max(scores, key=scores.get)

# ---------------- GUI ----------------

window = tk.Tk()
window.title("EmoLayer Emoji Brain")
window.geometry("400x500")
window.configure(bg="#111")

# BIG EMOJI DISPLAY
emoji_label = tk.Label(
    window,
    text="😐",
    font=("Segoe UI Emoji", 120),
    bg="#111",
    fg="white"
)
emoji_label.pack(pady=40)

# CHAT BOX
chat = scrolledtext.ScrolledText(window, height=8, state="disabled", bg="#1e1e1e", fg="white")
chat.pack(pady=10)

# ---------------- ANIMATION STATE ----------------

frames = ["😐"]
frame_i = 0

# ---------------- ANIMATION LOOP ----------------

def animate():
    global frame_i

    emoji = frames[frame_i % len(frames)]
    emoji_label.config(text=emoji)

    frame_i += 1
    window.after(250, animate)

# ---------------- SEND ----------------

def send():
    global frames, frame_i

    text = entry.get()
    if not text.strip():
        return

    chat.config(state="normal")
    chat.insert(tk.END, f"You: {text}\n")

    emotion = detect(text)
    frames = transition_map.get(emotion, ["😐"])
    frame_i = 0

    chat.insert(tk.END, f"EmoLayer: {emotion}\n")
    chat.config(state="disabled")
    chat.yview(tk.END)

    entry.delete(0, tk.END)

# INPUT
entry = tk.Entry(window, font=("Arial",14))
entry.pack(pady=5)

btn = tk.Button(window, text="Send", command=send)
btn.pack()

window.bind('<Return>', lambda e: send())

animate()
window.mainloop()