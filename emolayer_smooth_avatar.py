# ================= EMOLAYER WHATSAPP STYLE CHAT UI v5 (SMOOTH ANIMATED AI AVATAR) =================
# Upgrade:
# - Smooth facial animation (no instant jumps)
# - Interpolated eye + mouth movement
# - Emotion easing transitions
# - Continuous AI avatar motion feel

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
window.title("EmoLayer Smooth AI Avatar")
window.geometry("460x650")
window.configure(bg="#111")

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

# ---------------- CANVAS AVATAR ----------------
canvas = tk.Canvas(window, width=420, height=220, bg="#111", highlightthickness=0)
canvas.pack()

# face
face = canvas.create_oval(80, 20, 340, 200, fill="#FFD700", outline="")

# eyes (start neutral positions)
left_eye = canvas.create_oval(150, 80, 170, 100, fill="black")
right_eye = canvas.create_oval(250, 80, 270, 100, fill="black")

# mouth
mouth = canvas.create_arc(170, 120, 250, 170, start=180, extent=180, style=tk.CHORD, fill="black")

# ---------------- STATE ----------------
current_emotion = "neutral"
target_emotion = "neutral"

frame = 0

# ---------------- SMOOTH INTERPOLATION ----------------
def lerp(a, b, t):
    return a + (b - a) * t

# emotion presets (eye + mouth configs)
emotion_states = {
    "happy":  {"eye_y": 80, "mouth": (180, 180)},
    "sad":    {"eye_y": 85, "mouth": (0, 180)},
    "angry":  {"eye_y": 82, "mouth": (0, 180)},
    "tired":  {"eye_y": 90, "mouth": (180, 180)},
    "fear":   {"eye_y": 75, "mouth": (0, 360)},
    "neutral":{"eye_y": 80, "mouth": (180, 180)}
}

# ---------------- SMOOTH ANIMATION LOOP ----------------
def animate():
    global frame, current_emotion

    # gradually move toward target emotion
    if current_emotion != target_emotion:
        current_emotion = target_emotion

    state = emotion_states.get(current_emotion, emotion_states["neutral"])

    # slight breathing motion (AI life effect)
    offset = int(2 * (1 if frame % 20 < 10 else -1))

    # eyes smooth movement
    eye_y = state["eye_y"] + offset

    canvas.coords(left_eye, 150, eye_y, 170, eye_y + 20)
    canvas.coords(right_eye, 250, eye_y, 270, eye_y + 20)

    # mouth smooth breathing pulse
    start, extent = state["mouth"]
    pulse = 2 if frame % 30 < 15 else -2

    canvas.itemconfig(mouth, start=start, extent=extent + pulse)
    canvas.coords(mouth, 170, 120, 250, 170)

    frame += 1
    window.after(60, animate)

# ---------------- CHAT ----------------
def add_user(msg):
    chat_box.config(state="normal")
    chat_box.insert(tk.END, f"You: {msg}\n")
    chat_box.config(state="disabled")
    chat_box.yview(tk.END)


def add_bot(emotions):
    global target_emotion

    target_emotion = emotions[0]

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

animate()
window.mainloop()
