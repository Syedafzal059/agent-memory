# app/vector_store/faiss_manager.py

import os
import faiss
import numpy as np


EMBEDDING_DIMENSION = 384

INDEX_PATH = "app/vector_store/index/memory.index"


def create_faiss_index():
    index = faiss.IndexFlatL2(EMBEDDING_DIMENSION)

    return index


def add_embedding_to_index(index, embedding):
    embedding = np.array([embedding])

    index.add(embedding)

    vector_id = index.ntotal - 1

    return vector_id


def save_faiss_index(index):
    faiss.write_index(index, INDEX_PATH)


def load_faiss_index():
    if os.path.exists(INDEX_PATH):
        return faiss.read_index(INDEX_PATH)

    return create_faiss_index()


def search_similar_embeddings(
    index, 
    query_embedding,
    top_k =5
):
    query_embedding = np.array([query_embedding], dtype = "float32")
    distances, indices = index.search(
        query_embedding,
        top_k
    )  
    return distances[0], indices[0]


if __name__ =="__main__":
#     from app.vector_store.faiss_manager import (
#     create_faiss_index,
#     add_embedding_to_index
# )

#     from app.embeddings.embedding_service import generate_embedding


#     index = create_faiss_index()

#     embedding = generate_embedding(
#     "User prefers Python"
#     )

#     vector_id = add_embedding_to_index(
#     index,
#     embedding
# )

#     print(vector_id)
#     print(index.ntotal)
    # from app.vector_store.faiss_manager import (
    # create_faiss_index,
    # save_faiss_index
    # )

    # index = create_faiss_index()

    # save_faiss_index(index)

    # print("FAISS index saved")
    # index = load_faiss_index()

    # print(index.ntotal)
    from app.vector_store.faiss_manager import (
    create_faiss_index,
    add_embedding_to_index,
    search_similar_embeddings
    )

    from app.embeddings.embedding_service import generate_embedding


    index = create_faiss_index()

    texts = [
    "User prefers Python",
    "User likes football",
    "User works with LangGraph"
]

    for text in texts:
        embedding = generate_embedding(text)
        add_embedding_to_index(index, embedding)

    query_embedding = generate_embedding(
    "What programming language does the user use?"
)

    distances, indices = search_similar_embeddings(
    index,
    query_embedding
)

    print(indices)
    print(distances)