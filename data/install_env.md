# Installation de l'environnement

## Prérequis
- Python 3.10 ou supérieur
- Git et accès au dépôt `chatbot-support-technique`
- Connexion internet pour télécharger les dépendances et les modèles

## Configuration locale
1. Créer un environnement virtuel : `python -m venv .venv`
2. Activer l'environnement : `.venv\Scripts\activate` (Windows) ou `source .venv/bin/activate` (Linux/Mac)
3. Installer les dépendances : `pip install -r requirements.txt`
4. Copier `.env.example` vers `.env` et renseigner les clés API (ne jamais commiter `.env`).

## Erreurs fréquentes
- `ModuleNotFoundError` : vérifier que l'environnement virtuel est activé.
- Clé API manquante : vérifier la présence des variables dans `.env`.

## Installer Python
Télécharger Python 3.10 ou supérieur sur python.org et cocher « Add Python to PATH ».

## Installer Git et VS Code
Télécharger Git sur git-scm.com et VS Code sur code.visualstudio.com.

## Erreur « python n'est pas reconnu »
Réinstaller Python en cochant « Add Python to PATH », puis rouvrir le terminal.

## PowerShell bloque l'activation
Exécuter :
```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
