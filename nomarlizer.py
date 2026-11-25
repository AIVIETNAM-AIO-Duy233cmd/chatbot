import re
import unicodedata

def normalize_question(text: str) -> str:
    text = unicodedata.normalize('NFC', text)
    text = text.lower()
    text = re.sub(r'[?!]+', '', text)
    abbreviations = {}
    words = text.split()
    text = ' '.join(abbreviations.get(word, word) for word in words)
    text = ''.join(text.split())
    return text
