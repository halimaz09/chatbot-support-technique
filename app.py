import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.set_page_config(
    page_title="Chatbot Support Technique (RAG)",
    page_icon="🛠️",
    layout="wide",
)

st.title("🛠️ Chatbot Support Technique Interne (RAG)")
st.caption("Assistant basé sur les procédures et guides techniques du projet.")

api_key = os.getenv("LLM_API_KEY", "").strip()
if not api_key:
    st.warning("Ajoute `LLM_API_KEY` dans un fichier `.env` (voir `.env.example`).")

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

    # Intégration RAG à brancher dès que src/loader.py, src/vector_store.py et src/llm.py sont prêts
    response = (
        "Interface prête. Branche ici l'appel vers `src/loader.py`, "
        "`src/vector_store.py` et `src/llm.py`."
    )

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
