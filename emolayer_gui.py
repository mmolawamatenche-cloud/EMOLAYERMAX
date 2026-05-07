# ================= EMOLAYER GUI DEMO =================

import tkinter as tk

# ---------------- EMOTION MAP ----------------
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

# ---------------- EMOTION DETECTOR ----------------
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

# ---------------- GUI ACTION ----------------
def send():
    user_text = entry.get()

    emotion = detect(user_text)
    emoji = emoji_map[emotion]

    output_label.config(
        text=f"{emoji} Emotion: {emotion}"
    )

    entry.delete(0, tk.END)

# ---------------- GUI WINDOW ----------------
window = tk.Tk()
window.title("EmoLayer AI GUI")
window.geometry("400x300")
window.config(bg="#1e1e1e")

title = tk.Label(
    window,
    text="🧠 EmoLayer Emotion AI",
    font=("Arial", 16),
    fg="white",
    bg="#1e1e1e"
)
title.pack(pady=10)

entry = tk.Entry(window, font=("Arial", 14), width=30)
entry.pack(pady=10)

button = tk.Button(
    window,
    text="Detect Emotion",
    command=send,
    font=("Arial", 12)
)
button.pack(pady=5)

output_label = tk.Label(
    window,
    text="",
    font=("Arial", 18),
    fg="cyan",
    bg="#1e1e1e"
)
output_label.pack(pady=20)

window.mainloop()