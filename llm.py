"""
llm.py
------
Job: send the final prompt (instruction + retrieved chunks + question)
     to a free LLM API and return the generated answer.

Why it exists: separates "which API we use" from the rest of the app.
If you want to switch from Gemini to Groq later, you only change this file.

Get a free Gemini key at: https://aistudio.google.com/app/apikey
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()  # reads GEMINI_API_KEY from your .env file

_GEMINI_MODEL_NAME = "gemini-flash-latest"  # always points to Google's current Flash model

_configured = False


def _ensure_configured():
    global _configured
    if not _configured:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key or api_key == "your_key_here":
            raise ValueError(
                "GEMINI_API_KEY is missing. Copy .env.example to .env "
                "and paste your real key from https://aistudio.google.com/app/apikey"
            )
        genai.configure(api_key=api_key)
        _configured = True


def build_prompt(question: str, context_chunks: list[str]) -> str:
    """
    Combine instruction + retrieved chunks + question into one prompt.
    This is the "Build the prompt" box in the guide's Stage B diagram.
    """
    context_text = "\n\n---\n\n".join(context_chunks)

    prompt = f"""You are a helpful assistant. Answer the question using ONLY
the context below. If the answer is not contained in the context, say
"I couldn't find that in the document." Do not use outside knowledge.

Context:
{context_text}

Question: {question}

Answer:"""
    return prompt


def generate_answer(question: str, context_chunks: list[str]) -> str:
    """Call the Gemini API and return the generated answer text."""
    _ensure_configured()

    prompt = build_prompt(question, context_chunks)

    model = genai.GenerativeModel(_GEMINI_MODEL_NAME)
    response = model.generate_content(prompt)

    return response.text
