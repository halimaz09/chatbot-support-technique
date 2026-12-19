# Chatbot Support Technique Interne (RAG)

Assistant pour répondre aux questions récurrentes des étudiants (procédures TP, installation d'environnements) à partir d'une base de connaissances interne.

## Structure du projet

```text
chatbot-support-technique/
├── app.py                  # Interface Streamlit & intégration RAG
├── requirements.txt        # Dépendances Python
├── .env.example            # Exemple de variables d'environnement
├── data/                   # Documentation technique (Markdown)
│   ├── install_env.md
│   └── procedures_tp.md
└── src/                    # Modules RAG
    ├── __init__.py
    ├── loader.py           # Chargement et chunking des documents
    ├── vector_store.py     # Embeddings et recherche vectorielle
    └── llm.py              # Génération de réponses via LLM
