# Procédures TP

- Lire l'énoncé avant de commencer.
- Vérifier les prérequis et les versions demandées.
- Tester le code et préparer le compte rendu demandé.

## TP 1 — Préparation et vérification de l'environnement
- Objectif : valider l'exécution des scripts Python et l'accès aux fichiers du projet.
- Étapes :
  1. Ouvrir le projet dans VS Code.
  2. Vérifier la branche Git active avec `git branch -vv`.
  3. Lancer un test d'import des modules de `src/`.
- Vérification : aucune erreur d'import ni de chemin relatif.

## TP 2 — Ingestion et découpage des documents (RAG)
- Objectif : charger les fichiers `.md` depuis `data/` et produire des chunks avec métadonnées.
- Étapes :
  1. Vérifier que chaque section possède un titre Markdown clair (`#`, `##`, `###`).
  2. Exécuter `load_and_chunk_docs()` depuis `src/loader.py`.
  3. Contrôler `id`, `source`, `section` et `chunk_index` sur chaque chunk généré.
- Vérification : la liste retournée n'est pas vide et chaque chunk contient un texte lisible.