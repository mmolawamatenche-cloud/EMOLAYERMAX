# =========================================================
# FILE NAME: emolayer_gui_full.py
# FULL COLORFUL ANIMATED GUI FOR EMOLAYER AI
# =========================================================

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence
import random
import time

# =========================================================
# WINDOW SETUP
# =========================================================

root = tk.Tk()
root.title("EmoLayer AI")
root.geometry("1000x700")
root.configure(bg="#121212")

# =========================================================
# COLOR THEMES
# =========================================================

BG_COLOR = "#121212"
CHAT_BG = "#1E1E1E"
INPUT_BG = "#2A2A2A"
TEXT_COLOR = "white"

# Emotion Colors
emotion_colors = {
    "happy": "#FFD93D",
    "sad": "#5DA9FF",
    "angry": "#FF4C4C",
    "shock": "#C77DFF",
    "meh": "#9E9E9E",
    "love": "#FF66B2",
    "desperate": "#FF914D",
    "neutral": "#FFFFFF"
}

# =========================================================
# EMOTION ENGINE
# =========================================================

emotion_keywords = {

    "happy": [
        "happy", "awesome", "great",
        "yay", "love", "excited", "lit"
    ],

    "sad": [
        "sad", "cry", "hurt",
        "miss", "pain", "lonely"
    ],

    "angry": [
        "hate", "mad", "annoying",
        "stupid", "angry"
    ],

    "shock": [
        "wow", "crazy", "blown my mind",
        "unbelievable", "bruh"
    ],

    "meh": [
        "meh", "whatever",
        "okay then", "idc"
    ],

    "love": [
        "i love you", "love you",
        "my heart"
    ],

    "desperate": [
        "please help",
        "need help",
        "begging"
    ]
}


def detect_emotion(text):

    text = text.lower()

    detected = []

    for emotion, words in emotion_keywords.items():
        for word in words:
            if word in text:
                detected.append(emotion)

    if not detected:
        return "neutral"

    return detected[0]


# =========================================================
# EMOJI SYSTEM
# =========================================================

emoji_map = {

    "happy": "😂",
    "sad": "😭",
    "angry": "😡",
    "shock": "🤯",
    "meh": "😐",
    "love": "😍",
    "desperate": "🥺",
    "neutral": "🙂"
}

# =========================================================
# TITLE
# =========================================================

title = tk.Label(
    root,
    text="EmoLayer AI",
    font=("Arial Black", 28),
    bg=BG_COLOR,
    fg="#00F5FF"
)

title.pack(pady=10)

# =========================================================
# CHAT FRAME
# =========================================================

chat_frame = tk.Frame(
    root,
    bg=CHAT_BG,
    bd=0
)

chat_frame.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True
)

chat_box = tk.Text(
    chat_frame,
    bg=CHAT_BG,
    fg=TEXT_COLOR,
    font=("Consolas", 14),
    wrap="word",
    bd=0
)

chat_box.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

chat_box.config(state="disabled")

# =========================================================
# EMOJI DISPLAY
# =========================================================

emoji_label = tk.Label(
    root,
    text="🙂",
    font=("Arial", 120),
    bg=BG_COLOR
)

emoji_label.pack(pady=10)

# =========================================================
# ANIMATION SYSTEM
# =========================================================

emoji_sizes = [120, 125, 130, 125]
animation_index = 0


def animate_emoji():

    global animation_index

    size = emoji_sizes[animation_index]

    emoji_label.config(font=("Arial", size))

    animation_index += 1

    if animation_index >= len(emoji_sizes):
        animation_index = 0

    root.after(150, animate_emoji)


animate_emoji()

# =========================================================
# TYPING EFFECT
# =========================================================

def type_message(message, color="white"):

    chat_box.config(state="normal")

    chat_box.tag_configure(color, foreground=color)

    for char in message:

        chat_box.insert("end", char, color)

        chat_box.see("end")

        root.update()

        time.sleep(0.01)

    chat_box.insert("end", "\n\n")

    chat_box.config(state="disabled")


# =========================================================
# SEND MESSAGE
# =========================================================

def send_message():

    user_text = input_box.get()

    if user_text.strip() == "":
        return

    input_box.delete(0, "end")

    emotion = detect_emotion(user_text)

    emoji = emoji_map[emotion]

    color = emotion_colors[emotion]

    # USER MESSAGE
    type_message(f"You: {user_text}", "#00F5FF")

    # AI RESPONSE
    responses = {

        "happy": [
            "That sounds amazing 😂",
            "Yooo that's awesome 🔥",
            "I love this energy 😄"
        ],

        "sad": [
            "I can feel the sadness 😭",
            "Stay strong 🥺",
            "Things will get better 💙"
        ],

        "angry": [
            "Whoa calm down 😡",
            "That sounds frustrating 🔥",
            "I understand your anger."
        ],

        "shock": [
            "Mind officially blown 🤯",
            "That is INSANE 😱",
            "No wayyyyy 🤯"
        ],

        "meh": [
            "Very meh energy detected 😐",
            "You sound uninterested 😶",
            "Okay then 😐"
        ],

        "love": [
            "Awww that's beautiful 😍",
            "Love detected 💖",
            "My heart is melting 🥺"
        ],

        "desperate": [
            "I can sense desperation 🥺",
            "I'm here for you 💙",
            "You really need help right now."
        ],

        "neutral": [
            "Interesting 🙂",
            "Tell me more 😄",
            "I'm listening 👀"
        ]
    }

    ai_response = random.choice(responses[emotion])

    type_message(f"EmoLayer AI: {ai_response}", color)

    # CHANGE EMOJI
    emoji_label.config(
        text=emoji,
        fg=color
    )

    # WINDOW FLASH EFFECT
    root.configure(bg=color)

    root.after(
        200,
        lambda: root.configure(bg=BG_COLOR)
    )


# =========================================================
# INPUT FRAME
# =========================================================

bottom_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

bottom_frame.pack(
    fill="x",
    padx=20,
    pady=20
)

input_box = tk.Entry(
    bottom_frame,
    font=("Arial", 16),
    bg=INPUT_BG,
    fg="white",
    insertbackground="white",
    bd=0
)

input_box.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=12,
    padx=(0, 10)
)

# =========================================================
# SEND BUTTON
# =========================================================

send_button = tk.Button(
    bottom_frame,
    text="SEND",
    font=("Arial Black", 14),
    bg="#00F5FF",
    fg="black",
    activebackground="#00D9FF",
    padx=20,
    pady=10,
    bd=0,
    command=send_message
)

send_button.pack(side="right")

# =========================================================
# ENTER KEY SUPPORT
# =========================================================

root.bind(
    "<Return>",
    lambda event: send_message()
)

# =========================================================
# START MESSAGE
# =========================================================

type_message(
    "EmoLayer AI Activated 🤖🔥",
    "#00F5FF"
)

type_message(
    "Type anything and I will detect emotions in real time.",
    "white"
)

# =========================================================
# START APP
# =========================================================

root.mainloop()