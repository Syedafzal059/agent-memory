# app/memory/memory_extractor.py

MIN_MEMORY_LENGTH = 15

IMPORTANT_KEYWORDS = [
    "prefer",
    "favorite",
    "always",
    "never",
    "important",
    "remember",
    "birthday",
    "name",
    "work",
    "project",
]


def should_store_memory(text):
    text = text.lower()

    if len(text) < MIN_MEMORY_LENGTH:
        return False

    for keyword in IMPORTANT_KEYWORDS:
        if keyword in text:
            return True

    return False
