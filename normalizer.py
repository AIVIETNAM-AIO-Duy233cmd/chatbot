import re
import unicodedata
import json
from pathlib import Path

file_path = Path(__file__).parent / "responses" / "normalization.json"

with open(file_path, "r", encoding="utf-8") as file:
    abbreviations = json.load(file)

def normalize_question(text: str) -> str:
    text = unicodedata.normalize('NFC', text)
    text = text.lower()
    text = re.sub(r'[?!]+', '', text)
    words = text.split()
    text = ' '.join(abbreviations.get(word, word) for word in words)
    return text
