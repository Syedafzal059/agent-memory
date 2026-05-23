# app/memory/memory_manager.py

from app.database.sqlite_manager import insert_memory, get_memory_by_id

from app.embeddings.embedding_service import generate_embedding

from app.vector_store.faiss_manager import (
    load_faiss_index,
    add_embedding_to_index,
    save_faiss_index,
    search_similar_embeddings,
)

from app.vector_store.vector_mapper import load_id_map, save_id_map

from app.memory.memory_extractor import should_store_memory
from app.memory.memory_scorer import calculate_memory_score


def store_memory(user_id, memory_type, content, summary):
    if not should_store_memory(content):
        return None

    importance = calculate_memory_score(
        memory_type=memory_type,
        content=content,
    )

    embedding = generate_embedding(content)

    index = load_faiss_index()

    vector_id = add_embedding_to_index(index, embedding)

    memory_id = insert_memory(
        user_id=user_id,
        memory_type=memory_type,
        content=content,
        summary=summary,
        importance=importance,
        vector_id=vector_id,
    )

    id_map = load_id_map()
    id_map[vector_id] = memory_id
    save_id_map(id_map)

    save_faiss_index(index)

    return memory_id


def retrieve_memories(query, top_k=5):
    query_embedding = generate_embedding(query)

    index = load_faiss_index()

    distances, indices = search_similar_embeddings(
        index=index,
        query_embedding=query_embedding,
        top_k=top_k,
    )

    id_map = load_id_map()

    retrieved_memories = []

    for vector_id in indices:
        if vector_id == -1:
            continue

        memory_id = id_map.get(vector_id)

        if not memory_id:
            continue

        memory = get_memory_by_id(memory_id)

        if memory:
            retrieved_memories.append(memory)

    return retrieved_memories


if __name__ == "__main__":
    result_1 = store_memory(
        user_id="user_1",
        memory_type="fact",
        content="ok",
        summary="short reply",
    )

    result_2 = store_memory(
        user_id="user_1",
        memory_type="preference",
        content="My favorite language is Python",
        summary="Prefers Python",
    )

    print(result_1)  # None — too short, skipped by should_store_memory
    print(result_2)  # memory id

    results = retrieve_memories("What language does the user use?")

    for memory in results:
        print(memory["content"])
