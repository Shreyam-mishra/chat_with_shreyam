"""
retriever.py
------------
Job: given a user's question, return the top matching chunks.

Why it exists: this is the actual "Information Retrieval" logic the guide
talks about in Section 5/6. It's the glue between embeddings.py (turns text
into vectors) and vectorstore.py (searches vectors).
"""

from embeddings import embed_query
from vectorstore import VectorStore


def retrieve_relevant_chunks(
    question: str,
    store: VectorStore,
    top_k: int = 4,
) -> list[str]:
    """
    1. Embed the question using the SAME model used for the document chunks.
    2. Search the vector store for the closest chunks.
    3. Return them as plain text, ready to be put into the LLM prompt.
    """
    question_vector = embed_query(question)
    top_chunks = store.search(question_vector, top_k=top_k)
    return top_chunks
