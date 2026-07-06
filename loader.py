"""
loader.py
---------
Job: take an uploaded file (PDF, DOCX, or TXT) and return its raw text.

Why it exists: files are stored as binary/formatted data. You cannot search
a PDF's raw bytes directly -- you first need to pull the plain text out of it.
"""

from pypdf import PdfReader
from docx import Document
import io


def load_pdf(file_bytes: bytes) -> str:
    """Extract all text from a PDF file's bytes."""
    reader = PdfReader(io.BytesIO(file_bytes))
    text_parts = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text_parts.append(page_text)
    return "\n".join(text_parts)


def load_docx(file_bytes: bytes) -> str:
    """Extract all text from a Word (.docx) file's bytes."""
    doc = Document(io.BytesIO(file_bytes))
    paragraphs = [p.text for p in doc.paragraphs]
    return "\n".join(paragraphs)


def load_txt(file_bytes: bytes) -> str:
    """Decode a plain text file's bytes into a string."""
    return file_bytes.decode("utf-8", errors="ignore")


def load_document(filename: str, file_bytes: bytes) -> str:
    """
    Main entry point: figures out the file type from its name
    and routes it to the right extractor.
    """
    lower_name = filename.lower()

    if lower_name.endswith(".pdf"):
        return load_pdf(file_bytes)
    elif lower_name.endswith(".docx"):
        return load_docx(file_bytes)
    elif lower_name.endswith(".txt"):
        return load_txt(file_bytes)
    else:
        raise ValueError(
            f"Unsupported file type: {filename}. Use PDF, DOCX, or TXT."
        )
