import tkinter as tk
import random
import time

# =========================================================
# WINDOW CONFIG
# =========================================================

root = tk.Tk()
root.title("EmoLayer Ultimate")
root.geometry("980x680")
root.configure(bg="#121212")
root.resizable(False, False)

BG_COLOR = "#121212"
CHAT_BG = "#1E1E1E"
INPUT_BG = "#2A2A2A"
TEXT_COLOR = "white"

emotion_keywords = {
    "happy": ["happy", "awesome", "great", "love", "excited", "yay"],
    "sad": ["sad", "cry", "hurt", "miss", "pain", "lonely"],
    "angry": ["hate", "mad", "annoyed", "stupid", "frustrated"],
    "shock": ["wow", "crazy", "unbelievable", "shocked", "no way"],
    "meh": ["meh", "okay", "fine", "whatever", "idc"],
    "desperate": ["help", "please", "need help", "desperate", "beg"],
    "love": ["i love you", "love you", "my heart", "love"],
}

emotion_colors = {
    "happy": "#FFD93D",
    "sad": "#5DA9FF",
    "angry": "#FF4C4C",
    "shock": "#C77DFF",
    "meh": "#9E9E9E",
    "desperate": "#FF914D",
    "love": "#FF66B2",
    "neutral": "#FFFFFF",
}

emoji_map = {
    "happy": "😂",
    "sad": "😭",
    "angry": "😠",
    "shock": "🤯",
    "meh": "😐",
    "desperate": "🥺",
    "love": "😍",
    "neutral": "🙂",
}

# =========================================================
# EMOTION DETECTION
# =========================================================

def detect_emotion(text):
    text = text.lower()
    for emotion, keywords in emotion_keywords.items():
        for keyword in keywords:
            if keyword in text:
                return emotion
    return "neutral"

# =========================================================
# UI BUILD
# =========================================================

title_label = tk.Label(
    root,
    text="EmoLayer Ultimate",
    font=("Arial Black", 28),
    bg=BG_COLOR,
    fg="#00F5FF"
)
title_label.pack(pady=(15, 5))

status_label = tk.Label(
    root,
    text="Type a message below and watch EmoLayer respond.",
    font=("Arial", 12),
    bg=BG_COLOR,
    fg="#CCCCCC"
)
status_label.pack(pady=(0, 15))

chat_frame = tk.Frame(root, bg=CHAT_BG)
chat_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))

chat_box = tk.Text(
    chat_frame,
    bg=CHAT_BG,
    fg=TEXT_COLOR,
    font=("Consolas", 14),
    wrap="word",
    bd=0,
    padx=10,
    pady=10,
    highlightthickness=0,
)
chat_box.pack(fill="both", expand=True)
chat_box.config(state="disabled")

emoji_label = tk.Label(
    root,
    text="🙂",
    font=("Arial", 108),
    bg=BG_COLOR,
)
emoji_label.pack(pady=10)

input_frame = tk.Frame(root, bg=BG_COLOR)
input_frame.pack(fill="x", padx=20, pady=(0, 20))

input_box = tk.Entry(
    input_frame,
    font=("Arial", 18),
    bg=INPUT_BG,
    fg=TEXT_COLOR,
    insertbackground=TEXT_COLOR,
    bd=0,
)
input_box.pack(side="left", fill="x", expand=True, ipady=14, padx=(0, 10))

send_button = tk.Button(
    input_frame,
    text="SEND",
    font=("Arial Black", 14),
    bg="#00F5FF",
    fg="#121212",
    activebackground="#00D9FF",
    activeforeground="#121212",
    bd=0,
    padx=24,
    pady=12,
    command=lambda: send_message(),
)
send_button.pack(side="right")

# =========================================================
# ANIMATION
# =========================================================

emoji_sizes = [108, 114, 120, 114]
animation_index = 0


def animate_emoji():
    global animation_index
    size = emoji_sizes[animation_index]
    emoji_label.config(font=("Arial", size))
    animation_index = (animation_index + 1) % len(emoji_sizes)
    root.after(160, animate_emoji)

animate_emoji()

# =========================================================
# MESSAGE HANDLING
# =========================================================

def type_message(message, color="white"):
    chat_box.config(state="normal")
    chat_box.tag_configure(color, foreground=color)
    for char in message:
        chat_box.insert("end", char, color)
        chat_box.see("end")
        root.update_idletasks()
        time.sleep(0.008)
    chat_box.insert("end", "\n\n")
    chat_box.config(state="disabled")


def send_message():
    user_text = input_box.get().strip()
    if not user_text:
        return
    input_box.delete(0, "end")
    user_emotion = detect_emotion(user_text)
    emoji = emoji_map.get(user_emotion, emoji_map["neutral"])
    color = emotion_colors.get(user_emotion, emotion_colors["neutral"])
    type_message(f"You: {user_text}", "#00F5FF")
    responses = {
        "happy": [
            "That's fantastic! 😄",
            "Keep that energy going! 😃",
            "I'm so happy for you! 🎉",
        ],
        "sad": [
            "I hear you. It's okay to feel sad. 😢",
            "I'm here with you. 💙",
            "Things will get better soon. 🌈",
        ],
        "angry": [
            "I understand your frustration. 😠",
            "Take a breath, you're not alone. 🧘",
            "Let's calm this down together. 💬",
        ],
        "shock": [
            "Whoa, that really surprised me too! 🤯",
            "Amazing reaction! 😲",
            "That's wild! Tell me more. 😯",
        ],
        "meh": [
            "Okay... I feel that. 😐",
            "Not every day is exciting. 😌",
            "Understood — keep going. 👍",
        ],
        "desperate": [
            "I'm here for you, truly. 🤝",
            "Let's take this one step at a time. 💛",
            "You don't have to face it alone. 🌟",
        ],
        "love": [
            "Aww, that's so sweet! 🥰",
            "Love is in the air. 💖",
            "That warmed my circuits. 😊",
        ],
        "neutral": [
            "Nice, tell me more. 🙂",
            "Interesting. I'm listening. 👂",
            "Cool, keep going. 👍",
        ],
    }
    ai_response = random.choice(responses[user_emotion])
    type_message(f"EmoLayer AI: {ai_response}", color)
    emoji_label.config(text=emoji, fg=color)
    root.configure(bg=color)
    root.after(220, lambda: root.configure(bg=BG_COLOR))

root.bind("<Return>", lambda event: send_message())

type_message("EmoLayer Ultimate is ready! Type something below.", "#00F5FF")

if __name__ == "__main__":
    root.mainloop()
