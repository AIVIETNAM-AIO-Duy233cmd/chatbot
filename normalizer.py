import re
import unicodedata


def normalize_question(text: str) -> str:
    text = unicodedata.normalize('NFC', text)
    text = text.lower()
    text = re.sub(r'[?!]+', '', text)
    text.split()
    return text
