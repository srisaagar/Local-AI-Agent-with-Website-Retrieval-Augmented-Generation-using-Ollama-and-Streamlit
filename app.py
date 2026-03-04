import streamlit as st
import os
import hashlib

from scraper import scrape_website
from chunker import chunk_text
from embedder import get_embedding
from vector_store import VectorStore
from agent import agent_response

st.set_page_config(page_title="Ollama RAG Agent", layout="wide")

st.title("🧠 Ollama AI Agent with Website RAG")
st.write("Powered by llama3 + nomic-embed-text")

# -----------------------------
# Session State Initialization
# -----------------------------
if "store" not in st.session_state:
    st.session_state.store = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "current_site_id" not in st.session_state:
    st.session_state.current_site_id = None


# -----------------------------
# Helper: Unique folder per site
# -----------------------------
def get_site_folder(url):
    site_hash = hashlib.md5(url.encode()).hexdigest()
    return f"vector_data/{site_hash}"


# -----------------------------
# Sidebar: Website Setup
# -----------------------------
st.sidebar.header("🔗 Website Setup")
url = st.sidebar.text_input("Enter Website URL")

if st.sidebar.button("Build / Load Knowledge Base"):
    if url:
        site_folder = get_site_folder(url)
        os.makedirs(site_folder, exist_ok=True)

        with st.spinner("Building or loading vector store..."):

            # If index exists → load
            if os.path.exists(f"{site_folder}/index.faiss"):

                dimension = len(get_embedding("test"))
                store = VectorStore.load(dimension, path=site_folder)

                st.session_state.store = store
                st.session_state.current_site_id = site_folder

                st.sidebar.success("Loaded existing knowledge base!")

            else:
                # Build new index
                content = scrape_website(url)
                chunks = chunk_text(content)

                first_embedding = get_embedding(chunks[0])
                dimension = len(first_embedding)

                store = VectorStore(dimension)

                for chunk in chunks:
                    embedding = get_embedding(chunk)
                    store.add(embedding, chunk)

                store.save(path=site_folder)

                st.session_state.store = store
                st.session_state.current_site_id = site_folder

                st.sidebar.success("Knowledge base built & saved!")

    else:
        st.sidebar.warning("Please enter a valid URL.")


# -----------------------------
# Chat Section
# -----------------------------
st.subheader("💬 Chat")

user_input = st.text_input("Ask a question:")

if st.button("Send"):
    if st.session_state.store is None:
        st.warning("Build knowledge base first from sidebar.")
    elif user_input:
        with st.spinner("Agent thinking..."):
            response = agent_response(user_input, st.session_state.store)

            st.session_state.chat_history.append(("You", user_input))
            st.session_state.chat_history.append(("Agent", response))


# -----------------------------
# Display Chat History (Bubbles)
# -----------------------------
for role, message in st.session_state.chat_history:

    if role == "You":
        st.markdown(
            f"""
            <div style="
                background-color:#1f77b4;
                padding:12px;
                border-radius:12px;
                margin-bottom:8px;
                color:white;
                text-align:right;
                max-width:75%;
                margin-left:auto;
            ">
            <strong>🧑 You</strong><br>{message}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f"""
            <div style="
                background-color:#262730;
                padding:12px;
                border-radius:12px;
                margin-bottom:8px;
                color:white;
                max-width:75%;
            ">
            <strong>🤖 Agent</strong><br>{message}
            </div>
            """,
            unsafe_allow_html=True
        )