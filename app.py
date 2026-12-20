import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


MODULES_STATUS = {
    "loader": False,
    "vector_store": False,
    "llm": False,
}

try:
    from src.loader import load_and_chunk_docs
    MODULES_STATUS["loader"] = True
except Exception:
    load_and_chunk_docs = None

try:
    from src.vector_store import build_or_load_vector_store, retrieve_context
    MODULES_STATUS["vector_store"] = True
except Exception:
    build_or_load_vector_store = None
    retrieve_context = None

try:
    from src.llm import generate_answer
    MODULES_STATUS["llm"] = True
except Exception:
    generate_answer = None


st.set_page_config(
    page_title="Support Technique IA • RAG",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
        .main-header {
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            padding: 1.6rem 2rem;
            border-radius: 16px;
            border: 1px solid #334155;
            margin-bottom: 1.5rem;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
        }
        .main-header h1 {
            color: #f8fafc;
            margin: 0;
            font-size: 1.9rem;
            font-weight: 700;
        }
        .main-header p {
            color: #94a3b8;
            margin: 0.4rem 0 0 0;
            font-size: 0.98rem;
        }
        .badge {
            display: inline-block;
            background: rgba(56, 189, 248, 0.15);
            color: #38bdf8;
            border: 1px solid rgba(56, 189, 248, 0.35);
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            margin-right: 0.4rem;
            margin-top: 0.75rem;
        }
        .status-card {
            background: rgba(30, 41, 59, 0.65);
            border: 1px solid #334155;
            border-radius: 10px;
            padding: 0.6rem 0.85rem;
            margin-bottom: 0.45rem;
            font-size: 0.88rem;
        }
        .stButton > button {
            border-radius: 10px;
            border: 1px solid #334155;
            transition: all 0.2s ease;
        }
        .stButton > button:hover {
            border-color: #38bdf8;
            color: #38bdf8;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

api_key = os.getenv("LLM_API_KEY", "").strip()
all_ready = all(MODULES_STATUS.values()) and bool(api_key)



@st.cache_resource(show_spinner=False)
def init_vector_store():
    if load_and_chunk_docs is None or build_or_load_vector_store is None:
        return None
    chunks = load_and_chunk_docs(data_dir="data", chunk_size=700, overlap=120)
    return build_or_load_vector_store(chunks)




with st.sidebar:
    st.markdown("## ⚙️ Tableau de bord")
    st.caption("Chatbot Support Technique Interne (RAG)")

    st.markdown("### 📦 État des modules")
    for name, label in [
        ("loader", "Ingestion (`loader.py`)"),
        ("vector_store", "Vector Store (`vector_store.py`)"),
        ("llm", "Modèle LLM (`llm.py`)"),
    ]:
        icon = "🟢" if MODULES_STATUS[name] else "🟡"
        state = "Prêt" if MODULES_STATUS[name] else "En attente"
        st.markdown(
            f'<div class="status-card">{icon} <b>{label}</b> — {state}</div>',
            unsafe_allow_html=True,
        )

    api_icon = "🟢" if api_key else "🔴"
    api_state = "Configurée" if api_key else "Manquante (.env)"
    st.markdown(
        f'<div class="status-card">{api_icon} <b>Clé API Groq</b> — {api_state}</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    if st.button("🗑️ Effacer la discussion", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()
    st.markdown("### 👥 Équipe projet")
    st.caption(
        "**Halima El Bekkaoui** (`SMI0040/24`)\n\n"
        "**Najiba Taoud** (`SMI0037/23`)\n\n"
        "**Ayat Alaoui Abou El Barakate** (`SMI0034/24`)"
    )


st.markdown(
    """
    <div class="main-header">
        <h1>🛠️ Assistant Support Technique Interne</h1>
        <p>Posez vos questions sur les procédures de TP, l'installation d'environnements et le dépannage technique.</p>
        <span class="badge">Architecture RAG</span>
        <span class="badge">Groq LLM</span>
        <span class="badge">Streamlit</span>
    </div>
    """,
    unsafe_allow_html=True,
)


if not all_ready:
    st.info(
        "ℹ️ **Mode prévisualisation actif** : l'interface est prête. Dès que les modules "
        "`src/` et la clé `LLM_API_KEY` (Groq) seront configurés, les réponses RAG s'activeront automatiquement."
    )


if not st.session_state.messages:
    st.markdown("#### 💡 Questions fréquentes")
    col1, col2, col3 = st.columns(3)
    suggestions = [
        ("🐍 Installer Python & venv", "Comment installer Python et créer un environnement virtuel (venv) ?"),
        ("📦 Erreur pip install", "Que faire si pip install échoue ou retourne une erreur ?"),
        ("📋 Procédures de TP", "Quelles sont les étapes générales pour démarrer un TP ?"),
    ]
    for col, (label, prompt_text) in zip([col1, col2, col3], suggestions):
        with col:
            if st.button(label, use_container_width=True):
                st.session_state.pending_prompt = prompt_text
                st.rerun()


for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

user_input = st.chat_input("Posez votre question technique ici...")
prompt = st.session_state.pending_prompt or user_input
st.session_state.pending_prompt = None

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):
        if not all_ready:
            missing = [k for k, v in MODULES_STATUS.items() if not v]
            if not api_key:
                missing.append("LLM_API_KEY (.env)")
            reply = (
                "Le pipeline RAG n'est pas encore totalement connecté.\n\n"
                f"**Éléments manquants :** {', '.join(f'`{m}`' for m in missing)}"
            )
            st.warning(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
        else:
            with st.spinner("Recherche dans la documentation et génération de la réponse..."):
                try:
                    store = init_vector_store()
                    context = retrieve_context(store, prompt, k=4)
                    answer = generate_answer(prompt, context, api_key)
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                except Exception as e:
                    err_msg = f"Une erreur est survenue lors du traitement : `{e}`"
                    st.error(err_msg)
                    st.session_state.messages.append({"role": "assistant", "content": err_msg})

