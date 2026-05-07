# ================= EMOLAYER DEMO (NO SETUP VERSION) =================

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

def run():
    print("\n🧠 EmoLayer Demo Started")
    print("Type 'exit' to stop\n")

    while True:
        text = input("You: ")

        if text.lower() == "exit":
            print("EmoLayer: Goodbye 👋")
            break

        emotion = detect(text)
        emoji = emoji_map[emotion]

        print(f"EmoLayer: {emoji} detected emotion → {emotion}\n")

run()