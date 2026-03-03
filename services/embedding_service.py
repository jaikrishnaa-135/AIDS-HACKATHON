from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

class VectorDB:
    def __init__(self):
        self.index = None
        self.texts = []

    def create_index(self, texts):
        self.texts = texts
        embeddings = model.encode(texts)
        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(embeddings))

    def search(self, query, k=3):
        query_vector = model.encode([query])
        distances, indices = self.index.search(np.array(query_vector), k)
        return [self.texts[i] for i in indices[0]]