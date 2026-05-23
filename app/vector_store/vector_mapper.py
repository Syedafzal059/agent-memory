import pickle
import os

ID_MAP_PATH = "app/vector_store/index/id_map.pkl"


def load_id_map():
    if not os.path.exists(ID_MAP_PATH):
        return {}

    with open(ID_MAP_PATH, "rb") as file:
        id_map = pickle.load(file)

    return id_map


if __name__ =="__main__":
    id_map = load_id_map()

    print(id_map)