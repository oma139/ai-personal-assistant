import json
from pathlib import Path

MEMORY_FILE = Path(__file__).parent / "conversation.json"


def save_history(history):
    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)
    except OSError as error:
        print(f"Could not save memory: {error}")


def load_history():
    if not MEMORY_FILE.exists():
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

        if isinstance(history, list):
            return history

        print("Memory file has an unexpected format.")
        return []

    except (OSError, json.JSONDecodeError) as error:
        print(f"Could not load memory: {error}")
        return []