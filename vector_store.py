import faiss
import numpy as np
import pickle
import os


class VectorStore:
    def __init__(self, dimension):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.text_chunks = []

    def add(self, embedding, text):
        vector = np.array([embedding]).astype("float32")
        self.index.add(vector)
        self.text_chunks.append(text)

    def search(self, query_embedding, top_k=3):
        query_vector = np.array([query_embedding]).astype("float32")
        distances, indices = self.index.search(query_vector, top_k)

        results = []
        for idx in indices[0]:
            if idx < len(self.text_chunks):
                results.append(self.text_chunks[idx])

        return results

    # 🔥 NEW: Save index
    def save(self, path="vector_data"):
        os.makedirs(path, exist_ok=True)
        faiss.write_index(self.index, f"{path}/index.faiss")

        with open(f"{path}/chunks.pkl", "wb") as f:
            pickle.dump(self.text_chunks, f)

    # 🔥 NEW: Load index
    @classmethod
    def load(cls, dimension, path="vector_data"):
        store = cls(dimension)
        store.index = faiss.read_index(f"{path}/index.faiss")

        with open(f"{path}/chunks.pkl", "rb") as f:
            store.text_chunks = pickle.load(f)

        return store