from sentence_transformers import SentenceTransformer
import numpy as np

MODEL_NAME = "BAAI/bge-small-en"

embedding_model = None


def load_embedding_model():
    global embedding_model 

    if embedding_model is None:
        embedding_model = SentenceTransformer(MODEL_NAME)
    return embedding_model


def generate_embedding(text):
    model = load_embedding_model()
    embedding = model.encode(text)
    embedding = np.array(embedding, dtype="float32")
    return embedding

if __name__ =="__main__":
    # model = load_embedding_model()
    # print(model)

    embedding = generate_embedding(
    "User prefers Python"
    )

    print(type(embedding))
    print(embedding.shape)
    print(embedding[:5])