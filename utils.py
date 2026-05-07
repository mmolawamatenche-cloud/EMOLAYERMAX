# ===================== utils.py =====================

conversation_memory = []

translations = {
    "hello": {"tswana": "dumela", "afrikaans": "hallo"},
    "thank you": {"tswana": "ke a leboga", "afrikaans": "dankie"},
    "i need help": {"tswana": "ke tlhoka thuso", "afrikaans": "ek het hulp nodig"},
    "i am sad": {"afrikaans": "Ek is hartseer", "tswana": "ke hutsafetse"},
    "i am angry": {"afrikaans": "Ek is boos", "tswana": "ke tshware"}
}

def save_memory(text):
    conversation_memory.append(text)

def translate(text, lang):
    text = text.lower()
    if text in translations:
        return translations[text].get(lang, text)
    return text