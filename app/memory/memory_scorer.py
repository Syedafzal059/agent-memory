# app/memory/memory_scorer.py

MEMORY_TYPE_WEIGHTS = {
    "preference": 0.9,
    "fact": 0.8,
    "task": 0.7,
    "summary": 0.5,
}


def calculate_memory_score(memory_type, content):
    base_score = MEMORY_TYPE_WEIGHTS.get(memory_type, 0.5)

    content_length_bonus = min(len(content) / 100, 0.1)

    final_score = base_score + content_length_bonus

    return round(final_score, 2)
