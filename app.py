import os
from pathlib import Path
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

# Imports sécurisés (ma ghadi-ch y-t-bloka 7ta y-kmlo Najiba o Ayat)
try:
    from src.loader import load_documents
except ImportError:
    load_documents = None

try:
    from src.vector_store import build_or_load_vector_store, retrieve_context
except ImportError:
    build_or_load_vector_store = None
    retrieve_context = None

try:
    from src.llm import generate_answer
except ImportError:
    generate_answer = None

st.set_page_config(
    page_title="Chatbot Support Technique (RAG)",
    page_icon="🛠️",
    layout="wide",
)

st.title("🛠️ Chatbot Support Technique Interne (RAG)")
st.caption("Assistant basé sur les procédures et guides techniques du projet.")

# Check dyal .env
api_key = os.getenv("LLM_API_KEY", "").strip()
if not api_key:
    st.warning("Ajoute `LLM_API_KEY` dans un fichier `.env` (voir `.env.example`).")

# Check dyal les fichiers f data/
md_files = sorted(Path("data").glob("*.md"))
with st.sidebar:
    st.subheader("État du projet")
    st.write(f"Fichiers Markdown dans `data/`: **{len(md_files)}**")
    st.write("`src/loader.py` :", "✅ prêt" if load_documents else "⏳ en attente")
    st.write("`src/vector_store.py` :", "✅ prêt" if build_or_load_vector_store and retrieve_context else "⏳ en attente")
    st.write("`src/llm.py` :", "✅ prêt" if generate_answer else "⏳ en attente")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Pose une question technique...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if load_documents and build_or_load_vector_store and retrieve_context and generate_answer and api_key:
        try:
            chunks = load_documents("data")
            store = build_or_load_vector_store(chunks)
            context = retrieve_context(store, prompt, k=4)
            response = generate_answer(prompt, context, api_key)
        except Exception as e:
            response = f"Erreur lors de l'exécution du pipeline RAG : `{e}`"
    else:
        response = (
            "Interface prête ! En attente des modules "
            "`src/loader.py`, `src/vector_store.py`, `src/llm.py` "
            "et/ou de la clé `LLM_API_KEY`."
        )

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
