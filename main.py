# ===================== main.py =====================
# EmoLayer Core Emotion Engine

emotion_keywords = {
    "happy": ["love", "happy", "thank", "great"],
    "sad": ["sad", "hurt", "cry", "pain"],
    "angry": ["hate", "angry", "annoyed"],
    "meh": ["ok", "fine", "meh"],
    "desperate": ["help", "need", "please"]
}

emotion_emojis = {
    "happy": "😄",
    "sad": "😢",
    "angry": "😠",
    "meh": "😐",
    "desperate": "😩"
}

def detect_emotion(text):
    text = text.lower()
    for emotion, words in emotion_keywords.items():
        for word in words:
            if word in text:
                return emotion
    return "meh"

def generate_response(text, emotion):
    if emotion == "happy":
        return "That's awesome! Keep going 😄"
    elif emotion == "sad":
        return "I feel you... things will get better 😢"
    elif emotion == "angry":
        return "Take a breath, calm down 😠"
    elif emotion == "desperate":
        return "I'm here for you, let's fix this 😩"
    else:
        return "Okay... meh 😐"