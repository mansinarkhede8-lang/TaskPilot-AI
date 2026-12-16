
import json
import os


MEMORY_FILE = "agent_memory.json"


def load_memory():
    """Load previous conversation history."""

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_memory(role, content):
    """Save a conversation message."""

    memory = load_memory()

    memory.append({
        "role": role,
        "content": content
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)


def clear_memory():
    """Clear all saved conversation history."""

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file)

