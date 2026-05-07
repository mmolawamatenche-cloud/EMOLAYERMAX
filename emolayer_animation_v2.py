# ================= EMOLAYER GUI + ANIMATION SYSTEM v2 =================
# Upgrade focus:
# - Smooth animated emoji system (particle + motion)
# - Emotion-based speed & intensity
# - Background mood shifting
# - More dynamic UI (no external libraries)

import tkinter as tk
import random

# ---------------- EMOTION MAP ----------------
emotion_map = {
    "happy": ["happy", "love", "great", "good", "amazing"],
    "sad": ["sad", "cry", "hurt", "pain"],
    "angry": ["angry", "hate", "annoy"],
    "funny": ["lol", "haha", "funny"],
    "tired": ["tired", "sleepy", "exhausted"],
    "fear": ["scared", "afraid", "panic"]
}

emoji_bank = {
    "happy": ["😄","😁","😊","✨","🌟"],
    "sad": ["😢","😭","💔","🥲"],
    "angry": ["😡","🤬","💢"],
    "funny": ["💀","😂","🤣","🤡"],
    "tired": ["🫩","😴","😪","🥱"],
    "fear": ["😱","😨","😰"],
    "neutral": ["😐","🤔","🫤"]
}

bg_colors = {
    "happy": "#1f6f3f",
    "sad": "#1b2a4a",
    "angry": "#4a1b1b",
    "funny": "#3a2f1b",
    "tired": "#2b2b2b",
    "fear": "#2a1b3d",
    "neutral": "#1a1a1a"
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

# ---------------- ANIMATION ENGINE ----------------
particles = []
current_emotion = "neutral"
frame_speed = 200

class Particle:
    def __init__(self, canvas, emoji):
        self.canvas = canvas
        self.emoji = emoji
        self.x = random.randint(50, 350)
        self.y = random.randint(50, 250)
        self.id = canvas.create_text(self.x, self.y, text=emoji, font=("Arial", 20))

    def move(self):
        self.y -= random.randint(1, 4)
        self.x += random.randint(-2, 2)
        self.canvas.move(self.id, random.randint(-2,2), -3)

        if self.y < 0:
            self.y = 300

# ---------------- UPDATE ANIMATION ----------------
def animate():
    global particles, current_emotion, frame_speed

    canvas.delete("all")

    # background mood
    canvas.config(bg=bg_colors.get(current_emotion, "#111"))

    # spawn particles
    if len(particles) < 12:
        emoji = random.choice(emoji_bank[current_emotion])
        particles.append(Particle(canvas, emoji))

    # move particles
    for p in particles:
        p.move()

    window.after(frame_speed, animate)

# ---------------- EMOTION DETECTOR ----------------
def send():
    global current_emotion, frame_speed

    text = entry.get()
    current_emotion = detect(text)

    # speed changes based on emotion intensity
    if current_emotion in ["angry", "fear"]:
        frame_speed = 120
    elif current_emotion in ["sad", "tired"]:
        frame_speed = 250
    else:
        frame_speed = 180

    entry.delete(0, tk.END)

# ---------------- GUI ----------------
window = tk.Tk()
window.title("EmoLayer Animation Engine v2")
window.geometry("400x400")
window.config(bg="#111")

canvas = tk.Canvas(window, width=400, height=300, bg="#111", highlightthickness=0)
canvas.pack()

entry = tk.Entry(window, font=("Arial", 14))
entry.pack(pady=5)

btn = tk.Button(window, text="Send Emotion", command=send)
btn.pack()

animate()
window.mainloop()
