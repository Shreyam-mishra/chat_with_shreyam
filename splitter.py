"""
splitter.py
-----------
Job: break long text into small, overlapping chunks.

Why it exists: an LLM can't (and shouldn't) read a 50-page document at once.
Small chunks let us search for *just the relevant part* later. The overlap
between chunks stops a sentence from being sliced in half at a chunk boundary.
"""

from typing import List


def split_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 100,
) -> List[str]:
    """
    Split text into overlapping chunks.

    chunk_size:    how many characters per chunk (guide recommends 500-1000)
    chunk_overlap: how many characters repeat between consecutive chunks
                   (guide recommends ~100), so context isn't lost mid-sentence
    """
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    # Clean up excess whitespace so chunks aren't wasted on blank lines
    text = " ".join(text.split())

    if not text:
        return []

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        # move the window forward, but re-include the last `chunk_overlap`
        # characters so the next chunk overlaps with this one
        start += chunk_size - chunk_overlap

    return chunks
