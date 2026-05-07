# ================= EMOLAYER REALISTIC AI AVATAR v6 =================
# Upgrade:
# - Face color changes (yellow → red when angry)
# - Eyebrows added for expression
# - Smooth transitions
# - More human-like reactions

import tkinter as tk
from tkinter import scrolledtext

# ---------------- EMOTION ENGINE ----------------
emotion_map = {
    "happy": ["happy", "love", "great", "good", "amazing"],
    "sad": ["sad", "cry", "hurt", "pain"],
    "angry": ["angry", "hate", "annoy", "mad"],
    "funny": ["lol", "haha", "funny"],
    "tired": ["tired", "sleepy", "exhausted"],
    "fear": ["scared", "afraid", "panic"]
}

# ---------------- DETECT ----------------
def detect(text):
    text = text.lower()
    scores = {}

    for emotion, words in emotion_map.items():
        for w in words:
            if w in text:
                scores[emotion] = scores.get(emotion, 0) + 1

    if not scores:
        return ["neutral"]

    return sorted(scores, key=scores.get, reverse=True)[:2]

# ---------------- GUI ----------------
window = tk.Tk()
window.title("EmoLayer Realistic Avatar")
window.geometry("460x650")
window.configure(bg="#111")

chat_box = scrolledtext.ScrolledText(window, wrap=tk.WORD, height=14, state="disabled", bg="#1e1e1e", fg="white")
chat_box.pack(pady=10)

canvas = tk.Canvas(window, width=420, height=220, bg="#111", highlightthickness=0)
canvas.pack()

# FACE (dynamic color)
face = canvas.create_oval(80, 20, 340, 200, fill="#FFD700", outline="")

# EYES
left_eye = canvas.create_oval(150, 80, 170, 100, fill="black")
right_eye = canvas.create_oval(250, 80, 270, 100, fill="black")

# EYEBROWS (NEW)
left_brow = canvas.create_line(150, 70, 170, 75, width=3)
right_brow = canvas.create_line(250, 75, 270, 70, width=3)

# MOUTH
mouth = canvas.create_arc(170, 120, 250, 170, start=180, extent=180, style=tk.CHORD, fill="black")

current_emotion = "neutral"

# ---------------- UPDATE FACE ----------------
def update_face():
    global current_emotion

    # HAPPY
    if current_emotion == "happy":
        canvas.itemconfig(face, fill="#FFD700")  # yellow
        canvas.coords(mouth, 170, 120, 250, 170)
        canvas.itemconfig(mouth, start=180, extent=180)
        canvas.coords(left_brow, 150, 70, 170, 70)
        canvas.coords(right_brow, 250, 70, 270, 70)

    # ANGRY
    elif current_emotion == "angry":
        canvas.itemconfig(face, fill="#FF3B3B")  # red
        canvas.itemconfig(mouth, start=0, extent=180)
        canvas.coords(left_brow, 150, 75, 170, 65)  # slanted
        canvas.coords(right_brow, 250, 65, 270, 75)

    # SAD
    elif current_emotion == "sad":
        canvas.itemconfig(face, fill="#FFD700")
        canvas.itemconfig(mouth, start=0, extent=180)
        canvas.coords(left_brow, 150, 75, 170, 75)
        canvas.coords(right_brow, 250, 75, 270, 75)

    # TIRED
    elif current_emotion == "tired":
        canvas.itemconfig(face, fill="#E0C200")
        canvas.coords(left_eye, 150, 90, 170, 95)
        canvas.coords(right_eye, 250, 90, 270, 95)

    # FEAR
    elif current_emotion == "fear":
        canvas.itemconfig(face, fill="#FFD700")
        canvas.itemconfig(mouth, start=0, extent=360)
        canvas.coords(left_brow, 150, 65, 170, 75)
        canvas.coords(right_brow, 250, 65, 270, 75)

    else:
        canvas.itemconfig(face, fill="#FFD700")
        canvas.itemconfig(mouth, start=180, extent=180)

    window.after(100, update_face)

# ---------------- CHAT ----------------
def send():
    global current_emotion

    text = entry.get()
    if not text.strip():
        return

    chat_box.config(state="normal")
    chat_box.insert(tk.END, f"You: {text}\n")

    emotions = detect(text)
    current_emotion = emotions[0]

    chat_box.insert(tk.END, f"EmoLayer: {current_emotion}\n")
    chat_box.config(state="disabled")
    chat_box.yview(tk.END)

    entry.delete(0, tk.END)

# INPUT
entry = tk.Entry(window, font=("Arial", 14))
entry.pack(pady=5)

btn = tk.Button(window, text="Send", command=send)
btn.pack()

window.bind('<Return>', lambda e: send())

update_face()
window.mainloop()
