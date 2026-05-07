# ===================== full_demo.py =====================

import os
import sys
import time

# Ensure the local project directory is first on sys.path so the local main.py is imported.
sys.path.insert(0, os.path.dirname(__file__))

from main import detect_emotion, generate_response, emotion_emojis
from utils import save_memory

class Colors:
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

def animate_emoji(emoji):
    for _ in range(2):
        print(emoji, end="\r")
        time.sleep(0.3)
        print("   ", end="\r")
        time.sleep(0.3)
    print(emoji)

def run():
    print(Colors.BLUE + "=== EmoLayer FULL DEMO STARTED ===" + Colors.RESET)

    while True:
        user = input(Colors.YELLOW + "You: " + Colors.RESET)

        if user.lower() == "exit":
            print("Goodbye 👋")
            break

        # Save memory
        save_memory(user)

        # Emotion detection
        emotion = detect_emotion(user)
        emoji = emotion_emojis[emotion]

        # Response
        response = generate_response(user, emotion)

        # Output
        print(Colors.GREEN + "EmoLayer: " + Colors.RESET + response)
        animate_emoji(emoji)

if __name__ == "__main__":
    run()