"""
embeddings.py
-------------
Job: convert text (chunks, and later the user's question) into vectors
     of numbers -- "embeddings".

Why it exists: computers can't compare "meaning" directly. Embeddings turn
meaning into numbers, so two pieces of text that mean similar things end up
as numerically close vectors -- even if they don't share any exact words.

We use `sentence-transformers`, which runs locally on your machine for free.
No API key needed for this part.
"""

from sentence_transformers import SentenceTransformer
import numpy as np

# This model is small, fast, and good enough for a student/demo project.
# It downloads once (a few hundred MB) the first time you run the app.
_MODEL_NAME = "all-MiniLM-L6-v2"

_model = None


def get_model() -> SentenceTransformer:
    """Load the embedding model once and reuse it (loading is slow)."""
    global _model
    if _model is None:
        _model = SentenceTransformer(_MODEL_NAME)
    return _model


def embed_texts(texts: list[str]) -> np.ndarray:
    """
    Turn a list of text chunks into a 2D numpy array of vectors.
    Shape: (number_of_texts, vector_dimension)
    """
    model = get_model()
    vectors = model.encode(texts, convert_to_numpy=True, show_progress_bar=False)
    return vectors.astype("float32")  # FAISS expects float32


def embed_query(query: str) -> np.ndarray:
    """Embed a single question the same way chunks were embedded."""
    return embed_texts([query])[0]
