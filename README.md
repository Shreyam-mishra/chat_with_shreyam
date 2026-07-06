# Document Q&A Chatbot (RAG) — Setup Guide

This is a working RAG chatbot: upload a PDF/DOCX/TXT, then ask questions
about it. It follows the exact architecture from the project guide.

## What's inside
| File | Job |
|---|---|
| `app.py` | The Streamlit UI — run this file |
| `loader.py` | Extracts text from PDF/DOCX/TXT |
| `splitter.py` | Breaks text into overlapping chunks |
| `embeddings.py` | Converts text into vectors (local, free, no API key) |
| `vectorstore.py` | FAISS index — stores and searches vectors |
| `retriever.py` | Given a question, returns the top matching chunks |
| `llm.py` | Calls the free Gemini API to generate the final answer |

## Step 1 — Install Python
You need Python 3.10 or 3.11. Check with:
```bash
python3 --version
```

## Step 2 — Get a free Gemini API key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with a Google account
3. Click "Create API key" and copy it

## Step 3 — Set up the project folder
```bash
cd rag_chatbot
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```
This step takes a few minutes the first time — it installs Streamlit,
FAISS, sentence-transformers, and the Gemini SDK.

## Step 4 — Add your API key
```bash
cp .env.example .env
```
Open `.env` in any text editor and replace `your_key_here` with the real
key you copied in Step 2. Save the file.

**Never share your `.env` file or upload it to GitHub.**

## Step 5 — Run the app
```bash
streamlit run app.py
```
This opens a browser tab at `http://localhost:8501`.

The first time you upload a file, it will take ~20–30 seconds because it's
downloading the embedding model (`all-MiniLM-L6-v2`, a few hundred MB).
After that, it's fast.

## Step 6 — Use it
1. Upload a PDF, DOCX, or TXT file
2. Wait for "ready" message
3. Type a question in the chat box
4. Expand "See the chunks used to answer this" to see exactly which parts
   of the document were retrieved — this is the IR step in action

## How to explain this in a viva (tie back to the guide)
- **Stage A (once per document):** `loader.py` → `splitter.py` →
  `embeddings.py` → `vectorstore.py`. This builds a searchable index.
- **Stage B (once per question):** the question is embedded with the same
  model (`retriever.py`), FAISS finds the closest chunks by meaning (not
  exact words), then `llm.py` builds a prompt from those chunks and calls
  Gemini to write the final answer.
- **Why semantic search, not keyword search:** a question like "how much
  does it cost?" will match a chunk that says "the price is $500" even
  though it shares almost no words with it — because embeddings capture
  meaning, not exact text.

## Common issues
| Problem | Fix |
|---|---|
| `GEMINI_API_KEY is missing` | You forgot Step 4, or didn't save `.env` |
| Very slow first upload | Normal — it's downloading the embedding model once |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again inside the activated venv |
| Answers say "I couldn't find that in the document" a lot | Try increasing `top_k` in `app.py`'s call to `retrieve_relevant_chunks`, or increase `chunk_size` in `splitter.py` |

## Extending it later (optional, good for bonus marks)
- Swap Gemini for Groq in `llm.py` — same pattern, different API call
- Try BM25 (keyword search) side-by-side with semantic search to show the
  difference the guide describes in Section 6
- Add a "sources" citation showing which page number a chunk came from
