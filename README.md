<div align="center">

# 🛠️ Chatbot Support Technique Interne (RAG)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-RAG-00C853?style=for-the-badge)
![GitHub](https://img.shields.io/badge/GitHub-Collaboratif-181717?style=for-the-badge&logo=github&logoColor=white)

**Assistant intelligent basé sur l'architecture RAG (Retrieval-Augmented Generation)**  
Répond aux questions techniques récurrentes des étudiants (procédures TP, installation d'environnements, dépannage) à partir d'une base de connaissances interne.

**Réalisé par :**  
**Halima** (`@halimaz09`) • **Najiba** (`@najibatd`) • **Ayat** (`@ayatalaoui`)

</div>

---

## 🎯 Objectifs du projet
- Centraliser la documentation technique interne (`data/`) dans une base interrogeable en langage naturel.
- Éviter les hallucinations du LLM en ancrant chaque réponse dans les procédures réelles du projet.
- Offrir une interface web interactive, fluide et résiliente via **Streamlit**.
- Organiser le projet de manière modulaire pour faciliter le travail collaboratif sur GitHub.

---

## 🏗️ Architecture Complète du Pipeline RAG

```text
╔══════════════════════════════════════════════════════════════════════════════════════════╗
║                        1. PHASE D'INGESTION & INDEXATION (Offline)                       ║
╚══════════════════════════════════════════════════════════════════════════════════════════╝

   ┌──────────────────────────┐        ┌──────────────────────────┐        ┌──────────────────────────┐
   │    📁 Base documentaire   │        │    📄 Ingestion / Split  │        │   🧠 Vector Store (DB)   │
   │  data/install_env.md     │ ─────► │      src/loader.py       │ ─────► │    src/vector_store.py   │
   │  data/procedures_tp.md   │        │   load_documents("data") │        │  Embeddings & Indexation │
   │   (Markdown interne)     │        │  Découpage en "chunks"   │        │   (ChromaDB / FAISS)     │
   └──────────────────────────┘        └──────────────────────────┘        └────────────┬─────────────┘
                                             Responsable : Najiba                       │
                                                                                        │ Index stocké
                                                                                        ▼ (ignoré par Git)
╔══════════════════════════════════════════════════════════════════════════════════════════╗
║                       2. PHASE DE REQUÊTE & GÉNÉRATION (Online)                          ║
╚══════════════════════════════════════════════════════════════════════════════════════════╝

   ┌──────────────────────────┐        ┌──────────────────────────┐        ┌──────────────────────────┐
   │  👤 Utilisateur (Chat)   │        │   🔍 Recherche Sémantique│        │    🤖 Génération LLM     │
   │         app.py           │ ─────► │    src/vector_store.py   │ ─────► │       src/llm.py         │
   │   Interface Streamlit    │ Question│ retrieve_context(q, k=4) │Contexte│ generate_answer(q, ctx)  │
   │  & Session History       │        │  Top-k passages trouvés  │ + Prompt│  API Key (.env sécurisé) │
   └────────────▲─────────────┘        └──────────────────────────┘        └────────────┬─────────────┘
                │                       Responsable : Ayat                              │
                │                                                                       │
                └───────────────────────────────────────────────────────────────────────┘
                                    Réponse finale affichée dans le chat
                                            Responsable : Halima
