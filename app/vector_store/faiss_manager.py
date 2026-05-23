import faiss
import numpy as np
EMBEDDING_DIMENSION = 384


def create_faiss_index():
    index = faiss.IndexFlatL2(EMBEDDING_DIMENSION)
    return index


def add_embedding_to_index(index, embedding):
    embedding = np.array([embedding])
    index.add(embedding)
    vector_id = index.ntotal-1
    return vector_id




if __name__ =="__main__":
    from app.vector_store.faiss_manager import (
    create_faiss_index,
    add_embedding_to_index
)

    from app.embeddings.embedding_service import generate_embedding


    index = create_faiss_index()

    embedding = generate_embedding(
    "User prefers Python"
    )

    vector_id = add_embedding_to_index(
    index,
    embedding
)

    print(vector_id)
    print(index.ntotal)