"""
vectorstore.py
--------------
Job: store chunk vectors, and search them for the closest match to a
     question's vector.

Why it exists: a normal database can't do "find me the nearest vector out
of 10,000" efficiently. FAISS (Facebook AI Similarity Search) is built
exactly for this -- it can search thousands of vectors in milliseconds.
"""

import faiss
import numpy as np


class VectorStore:
    def __init__(self):
        self.index = None          # the FAISS index itself
        self.chunks = []           # the original text, same order as vectors
        self.dimension = None

    def build(self, vectors: np.ndarray, chunks: list[str]):
        """
        Build a fresh index from a document's chunk vectors.
        Called once per uploaded document (Stage A in the guide).
        """
        self.dimension = vectors.shape[1]
        # IndexFlatL2 = exact nearest-neighbor search using Euclidean distance.
        # Simple and accurate -- perfect for a single document's worth of chunks.
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(vectors)
        self.chunks = chunks

    def search(self, query_vector: np.ndarray, top_k: int = 4) -> list[str]:
        """
        Find the top_k chunks closest in meaning to the query vector.
        Called once per user question (Stage B in the guide).
        """
        if self.index is None:
            raise ValueError("VectorStore is empty. Call build() first.")

        query_vector = query_vector.reshape(1, -1)  # FAISS wants a 2D array
        distances, indices = self.index.search(query_vector, top_k)

        # indices[0] holds the positions of the closest chunks
        results = [self.chunks[i] for i in indices[0] if i != -1]
        return results

    def is_ready(self) -> bool:
        return self.index is not None
