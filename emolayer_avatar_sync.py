import tkinter as tk
from tkinter import scrolledtext

# ---------------- EMOTION DATA ----------------

emotion_keywords = {
    "happy": ["happy","love","great","good"],
    "angry": ["angry","mad","annoy"],
    "pissed": ["pissed","furious","rage"],
    "sad": ["sad","hurt","cry"],
    "funny": ["lol","haha","funny"]
}

transition_map = {
    "happy": ["😐","🙂","😊","😄","😁"],
    "funny": ["😐","🙂","😄","😂"],
    "angry": ["🙂","😐","😠","😡"],
    "pissed": ["😀","😐","😤","🤬"],
    "sad": ["😐","😞","😢","😭"],
    "neutral": ["😐"]
}

# color transitions
color_map = {
    "happy": ["#FFD700","#FFE066","#FFF176"],
    "angry": ["#FFD700","#FF8C42","#FF3B3B"],
    "pissed": ["#FFD700","#FF5A36","#B80000"],
    "sad": ["#FFD700","#D6C36A","#AFAFAF"],
    "funny": ["#FFD700","#FFF176","#FFD700"],
    "neutral": ["#FFD700"]
}

# ---------------- DETECT ----------------

def detect(text):
    text = text.lower()
    scores = {}

    for emo, words in emotion_keywords.items():
        for w in words:
            if w in text:
                scores[emo] = scores.get(emo,0)+1

    if not scores:
        return "neutral"

    return max(scores, key=scores.get)

# ---------------- GUI ----------------

window = tk.Tk()
window.title("EmoLayer Synced Avatar")
window.geometry("460x650")
window.configure(bg="#111")

chat = scrolledtext.ScrolledText(window, height=12, state="disabled", bg="#1e1e1e", fg="white")
chat.pack(pady=10)

canvas = tk.Canvas(window, width=420, height=250, bg="#111", highlightthickness=0)
canvas.pack()

# FACE
face = canvas.create_oval(80,20,340,220, fill="#FFD700", outline="")

# EYES
left_eye = canvas.create_oval(150,90,170,110, fill="black")
right_eye = canvas.create_oval(250,90,270,110, fill="black")

# BROWS
left_brow = canvas.create_line(150,80,170,80, width=3)
right_brow = canvas.create_line(250,80,270,80, width=3)

# MOUTH
mouth = canvas.create_arc(170,130,250,180,start=180,extent=180,style=tk.CHORD, fill="black")

# EMOJI DISPLAY
emoji_text = canvas.create_text(210,40,text="😐",font=("Arial",24))

# ---------------- STATE ----------------

frames = ["😐"]
colors = ["#FFD700"]
frame_i = 0

# ---------------- ANIMATION ----------------

def animate():
    global frame_i

    emoji = frames[frame_i % len(frames)]
    color = colors[min(frame_i, len(colors)-1)]

    canvas.itemconfig(emoji_text, text=emoji)
    canvas.itemconfig(face, fill=color)

    update_face_shape(emoji)

    frame_i += 1
    window.after(250, animate)

# ---------------- FACE SYNC ----------------

def update_face_shape(emoji):

    # HAPPY
    if emoji in ["😊","😄","😁"]:
        canvas.itemconfig(mouth, start=180, extent=180)
        canvas.coords(left_brow,150,80,170,80)
        canvas.coords(right_brow,250,80,270,80)

    # ANGRY
    elif emoji in ["😠","😡","🤬"]:
        canvas.itemconfig(mouth, start=0, extent=180)
        canvas.coords(left_brow,150,85,170,70)
        canvas.coords(right_brow,250,70,270,85)

    # SAD
    elif emoji in ["😞","😢","😭"]:
        canvas.itemconfig(mouth, start=0, extent=180)
        canvas.coords(left_brow,150,85,170,85)
        canvas.coords(right_brow,250,85,270,85)

    # FUNNY
    elif emoji in ["😂"]:
        canvas.itemconfig(mouth, start=180, extent=180)

    # DEFAULT
    else:
        canvas.itemconfig(mouth, start=180, extent=180)
        canvas.coords(left_brow,150,80,170,80)
        canvas.coords(right_brow,250,80,270,80)

# ---------------- SEND ----------------

def send():
    global frames, colors, frame_i

    text = entry.get()
    if not text.strip():
        return

    chat.config(state="normal")
    chat.insert(tk.END, f"You: {text}\n")

    emotion = detect(text)

    frames = transition_map.get(emotion, ["😐"])
    colors = color_map.get(emotion, ["#FFD700"])
    frame_i = 0

    chat.insert(tk.END, f"EmoLayer: {emotion}\n")
    chat.config(state="disabled")
    chat.yview(tk.END)

    entry.delete(0, tk.END)

# ---------------- INPUT ----------------

entry = tk.Entry(window, font=("Arial",14))
entry.pack(pady=5)

btn = tk.Button(window, text="Send", command=send)
btn.pack()

window.bind('<Return>', lambda e: send())

animate()
window.mainloop()