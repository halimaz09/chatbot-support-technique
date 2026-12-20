
from groq import Groq


def generate_answer(query, context, api_key):
    """
    Génère une réponse à partir de la question de l'utilisateur
    et du contexte récupéré dans les documents techniques.
    """

    if not context:
        return (
            "Désolé, aucune information pertinente "
            "n'a été trouvée dans les documents de support technique."
        )

    client = Groq(api_key=api_key)

    system_prompt = """
    Tu es un assistant de support technique interne.

    Tu dois répondre à la question de l'utilisateur
    en utilisant uniquement les informations fournies
    dans le contexte.

    Règles à respecter :
    - Ne jamais inventer des informations.
    - Si la réponse n'est pas présente dans le contexte,
      indiquer clairement que l'information est indisponible.
    - Fournir des réponses claires, précises et utiles.
    - Répondre dans la même langue que la question.
    """

    user_prompt = f"""
    Contexte :
    {context}

    Question :
    {query}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0.2,
        max_tokens=1024
    )

    return response.choices[0].message.content
