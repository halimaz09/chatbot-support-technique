# 🛠️ Chatbot Support Technique Interne (RAG)

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Interface-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-RAG-success)
![Status](https://img.shields.io/badge/Statut-En%20développement-orange)

Assistant intelligent basé sur une architecture **RAG (Retrieval-Augmented Generation)** conçu pour répondre de manière fiable et contextualisée aux questions techniques récurrentes des étudiants (procédures de TP, installation d'environnements, dépannage), à partir d'une base de connaissances interne.

---

## 🎯 Objectifs du projet
- Centraliser la documentation technique interne (`data/`) dans une base interrogeable en langage naturel.
- Réduire les hallucinations du LLM en ancrant chaque réponse dans les documents réels du projet.
- Offrir une interface web simple, interactive et rapide via **Streamlit**.
- Structurer le code de façon modulaire pour faciliter le travail collaboratif et l'intégration continue sur GitHub.

---

## 🏗️ Architecture & Pipeline RAG

Le fonctionnement de l'application repose sur **4 étapes principales** :

```text
[1. Ingestion]        [2. Vectorisation]       [3. Récupération]       [4. Génération]
data/*.md        ──►  Embeddings + Index  ──►  Recherche sémantique ──► Réponse LLM contextualisée
(src/loader.py)       (src/vector_store.py)    (Top-k passages)         (src/llm.py -> app.py)
