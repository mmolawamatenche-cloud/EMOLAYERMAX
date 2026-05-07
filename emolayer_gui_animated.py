# ================= EMOLAYER GUI + ANIMATION =================

import tkinter as tk
import time

# ---------------- EMOTION MAP ----------------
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
    "angry": ["😡", "🤬", "😠", "💢"],
    "funny": ["💀", "😂", "🤣", "🤡"],
    "tired": ["🫩", "😴", "😪", "🥱"],
    "fear": ["😱", "😨", "😰"],
    "neutral": ["😐", "🤔", "🫤"]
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

# ---------------- ANIMATION SYSTEM ----------------
current_frames = []
frame_index = 0

def animate():
    global frame_index

    if current_frames:
        emoji_label.config(text=current_frames[frame_index])
        frame_index = (frame_index + 1) % len(current_frames)

    window.after(300, animate)  # loop every 300ms

# ---------------- SEND FUNCTION ----------------
def send():
    global current_frames, frame_index

    text = entry.get()
    emotion = detect(text)

    current_frames = emoji_frames[emotion]
    frame_index = 0

    result_label.config(text=f"Emotion: {emotion}")

    entry.delete(0, tk.END)

# ---------------- GUI ----------------
window = tk.Tk()
window.title("EmoLayer Animated AI")
window.geometry("400x350")
window.config(bg="#111")

title = tk.Label(window, text="🧠 EmoLayer AI", font=("Arial", 16), fg="white", bg="#111")
title.pack(pady=10)

emoji_label = tk.Label(window, text="😐", font=("Arial", 60), bg="#111")
emoji_label.pack(pady=10)

entry = tk.Entry(window, font=("Arial", 14), width=25)
entry.pack(pady=10)

btn = tk.Button(window, text="Detect Emotion", command=send)
btn.pack(pady=5)

result_label = tk.Label(window, text="", font=("Arial", 14), fg="cyan", bg="#111")
result_label.pack(pady=10)

# start animation loop
animate()

window.mainloop()