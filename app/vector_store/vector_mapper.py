import os
import pickle

ID_MAP_PATH = "app/vector_store/index/id_map.pkl"


def load_id_map():
    if not os.path.exists(ID_MAP_PATH) or os.path.getsize(ID_MAP_PATH) == 0:
        return {}

    with open(ID_MAP_PATH, "rb") as file:
        try:
            id_map = pickle.load(file)
        except EOFError:
            return {}

    return id_map


def save_id_map(id_map):
    os.makedirs(os.path.dirname(ID_MAP_PATH), exist_ok=True)

    with open(ID_MAP_PATH, "wb") as file:
        pickle.dump(id_map, file)


if __name__ == "__main__":
    id_map = load_id_map()

    print(id_map)
