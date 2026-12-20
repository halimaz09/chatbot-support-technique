
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


# Chargement du modèle d'embeddings
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def create_vector_store(documents):
    """
    Crée un index FAISS à partir des chunks fournis.
    """

    if not documents:
        raise ValueError("Aucun document disponible.")

    texts = [doc["text"] for doc in documents]

    embeddings = embedding_model.encode(
        texts,
        convert_to_numpy=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    return index, documents


def search_similar(query, vector_store, k=3):
    """
    Recherche les chunks les plus similaires à la question.
    """

    index, documents = vector_store

    query_embedding = embedding_model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(
        query_embedding,
        min(k, index.ntotal)
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue

        results.append({
            "text": documents[idx]["text"],
            "metadata": documents[idx]["metadata"],
            "score": float(score)
        })

    return results


def build_or_load_vector_store(chunks):
    """
    Crée l'index vectoriel à partir des chunks.
    """

    return create_vector_store(chunks)


def retrieve_context(store, query, k=4):
    """
    Récupère les passages pertinents
    et construit le contexte pour le modèle LLM.
    """

    results = search_similar(query, store, k=k)

    context = []

    for result in results:
        context.append(
            f"Source : {result['metadata']['source']}\n"
            f"Section : {result['metadata']['section']}\n"
            f"Contenu : {result['text']}"
        )

    return "\n\n".join(context)


def build_or_load_vector_store(chunks):
    """
    Crée l'index vectoriel à partir des chunks.
    """

    return create_vector_store(chunks)


def retrieve_context(store, query, k=4):
    """
    Récupère les passages les plus pertinents
    et construit le contexte destiné au LLM.
    """

    results = search_similar(query, store, k=k)

    if not results:
        return ""

    context = []

    for result in results:
        source = result["metadata"]["source"]
        section = result["metadata"]["section"]
        content = result["text"]

        context.append(
            f"Source : {source}\n"
            f"Section : {section}\n"
            f"Contenu : {content}"
        )

    return "\n\n".join(context)
