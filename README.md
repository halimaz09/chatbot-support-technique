```markdown
# Chatbot de Support Technique IA (RAG)

Assistant de support technique interne qui répond aux questions à partir de documents Markdown, grâce à une approche **RAG** (Retrieval-Augmented Generation).

## Fonctionnalités

- Chargement automatique des fichiers `.md` du dossier `data/`
- Découpage des documents par titres, puis en blocs avec chevauchement
- Recherche sémantique avec **FAISS**
- Réponses générées par un LLM via l’API **Groq**, à partir du contexte retrouvé
- Consigne stricte de ne rien inventer et de répondre dans la langue de la question

## Fonctionnement

1. **Chargement (`loader.py`)** : découpage par titres (`#` à `###`), blocs de 700 caractères maximum, avec un chevauchement de 120.
2. **Indexation (`vector_store.py`)** : embeddings `all-MiniLM-L6-v2`, normalisés (L2), stockés dans un index `IndexFlatIP` (similarité cosinus).
3. **Recherche** : sélection des passages les plus proches de la question, avec leur source et leur section.
4. **Génération (`llm.py`)** : modèle `openai/gpt-oss-20b` sur Groq (`temperature=0.2`, `max_tokens=1024`).

## Technologies

Python · Streamlit · Groq · Sentence-Transformers · FAISS · NumPy

## Structure du projet

```text
chatbot-support-technique/
├── data/               # Documents de support (.md)
├── src/
│   ├── __init__.py
│   ├── llm.py          # Génération des réponses
│   ├── loader.py       # Chargement et découpage
│   └── vector_store.py # Embeddings et recherche
├── app.py              # Application principale (Streamlit)
├── .env.example        # Modèle de configuration
├── requirements.txt    # Dépendances
└── README.md

```

## Installation

**Prérequis :** Python 3.9 ou plus, et une clé API [Groq](https://console.groq.com).

```bash
git clone [https://github.com/halimaz09/chatbot-support-technique.git](https://github.com/halimaz09/chatbot-support-technique.git)
cd chatbot-support-technique

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS

pip install -r requirements.txt

```

## Configuration

Copiez le fichier d’exemple, puis ajoutez votre clé API :

```bash
copy .env.example .env       # Windows
# cp .env.example .env       # Linux / macOS

```

```env
GROQ_API_KEY=votre_cle_api

```

> **Important :** Ne publiez jamais votre fichier `.env` sur GitHub.

## Lancement

```bash
streamlit run app.py

```

## Ajouter des documents

Placez vos fichiers `.md` directement dans `data/` (les sous-dossiers sont ignorés), avec des titres clairs (`#`, `##`, `###`), puis redémarrez l’application.

## Dépannage

| Problème | Solution |
| --- | --- |
| `Data directory not found` | Lancez la commande depuis la racine du projet |
| `Aucun document disponible` | Ajoutez au moins un fichier `.md` non vide dans `data/` |
| Erreur d’authentification Groq | Vérifiez votre clé dans le fichier `.env` |
| `ModuleNotFoundError` | Activez l’environnement virtuel et réinstallez les dépendances |

> **Note :** Le premier lancement peut être plus long, car le modèle d’embeddings (`all-MiniLM-L6-v2`) doit être téléchargé.

## Encadrement & Équipe

* **Encadrant :** Essaid El Haji
* **Équipe projet :**
* Halima El Bekkaoui (`SMI0040/24`)
* Najiba Taoud (`SMI0037/23`)
* Ayat Alaoui Abou El Barakate (`SMI0034/24`)



```

```
