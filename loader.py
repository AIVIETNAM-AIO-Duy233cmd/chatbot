import json
from pathlib import Path

def load_data():
    data = []
    data_dir = Path(__file__).parent / "responses"

    for file_path in data_dir.glob("*.json"):
        if file_path.name == "normalization.json":
            continue
        with open(file_path, "r", encoding="utf-8") as file:
            data.extend(json.load(file))

    return data