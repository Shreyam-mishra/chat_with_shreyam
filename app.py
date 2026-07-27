"""
app.py
------
Job: run the Streamlit web UI -- file upload box, chat window --
     and call the other modules in the right order.

Why it exists: gives the user something to click and type into.
This is the entry point of the whole project. Run it with:
    streamlit run app.py
"""

import streamlit as st

from loader import load_document
from splitter import split_text
from embeddings import embed_texts
from vectorstore import VectorStore
from retriever import retrieve_relevant_chunks
from llm import generate_answer

st.set_page_config(page_title="𝙎𝙚𝙖𝙘𝙝 𝙬𝙞𝙩𝙝 𝙨𝙝𝙧𝙚𝙮𝙖𝙢 𝘼𝙄 (RAG)", page_icon="✍")
st.title("𝙎𝙚𝙖𝙘𝙝 𝙬𝙞𝙩𝙝 𝙨𝙝𝙧𝙚𝙮𝙖𝙢 𝘼𝙄 ")
st.caption("Upload a PDF, DOCX, or TXT file, then ask questions about it.")

# --- Session state: keeps data alive between user interactions ---
if "vector_store" not in st.session_state:
    st.session_state.vector_store = VectorStore()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "processed_filename" not in st.session_state:
    st.session_state.processed_filename = None


# ============================================================
# STAGE A -- Preparing the document (runs once per uploaded file)
# ============================================================
uploaded_file = st.file_uploader("Upload a document", type=["pdf", "docx", "txt"])

if uploaded_file is not None:
    # Only reprocess if this is a NEW file (avoids re-embedding on every rerun)
    if st.session_state.processed_filename != uploaded_file.name:
        with st.spinner("Reading and indexing your document... (first run downloads the embedding model, ~30s)"):
            file_bytes = uploaded_file.read()

            # 1. Extract raw text
            raw_text = load_document(uploaded_file.name, file_bytes)

            # 2. Split into overlapping chunks
            chunks = split_text(raw_text, chunk_size=800, chunk_overlap=100)

            if not chunks:
                st.error("Couldn't extract any text from this file. Try a different file.")
            else:
                # 3. Embed every chunk
                vectors = embed_texts(chunks)

                # 4. Store in the vector index
                store = VectorStore()
                store.build(vectors, chunks)
                st.session_state.vector_store = store
                st.session_state.processed_filename = uploaded_file.name
                st.session_state.messages = []  # reset chat for the new document

        st.success(f"'{uploaded_file.name}' is ready. Ask a question below!")


# ============================================================
# STAGE B -- Answering (runs every time the user asks a question)
# ============================================================

# Show past conversation
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask a question about the document...")

if question:
    if not st.session_state.vector_store.is_ready():
        st.warning("Please upload a document first.")
    else:
        # Show the user's question immediately
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Searching the document..."):
                # 5. Retrieve the most relevant chunks (the IR step)
                relevant_chunks = retrieve_relevant_chunks(
                    question, st.session_state.vector_store, top_k=4
                )

            with st.spinner("Generating answer..."):
                try:
                    # 6. Build prompt + call the free LLM API
                    answer = generate_answer(question, relevant_chunks)
                except Exception as e:
                    answer = f"Something went wrong calling the LLM API: {e}"

            st.markdown(answer)

            # Optional: let the user see exactly which chunks were used
            with st.expander("See the chunks used to answer this"):
                for i, chunk in enumerate(relevant_chunks, 1):
                    st.markdown(f"**Chunk {i}:** {chunk}")

        st.session_state.messages.append({"role": "assistant", "content": answer})
