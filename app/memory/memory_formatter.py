# app/memory/memory_formatter.py


def format_memories_for_prompt(memories):
    if not memories:
        return ""

    formatted_memories = []

    for memory in memories:
        formatted_memory = (
            f"[{memory['memory_type'].upper()}] "
            f"{memory['content']}"
        )

        formatted_memories.append(
            formatted_memory
        )

    return "\n".join(formatted_memories)



if __name__ =="__main__":
    from app.memory.memory_formatter import (
        format_memories_for_prompt
)

    memories = [
    {
        "memory_type": "preference",
        "content": "User prefers Python"
    },
    {
        "memory_type": "task",
        "content": "User is building an AI memory system"
    }
]

    formatted = format_memories_for_prompt(
    memories
)

    print(formatted)