import requests
from src.config import settings
from src.models import NewsItem


def generate_reddit_post_from_news(item: NewsItem) -> tuple[str, str]:
    system_prompt = (
        "Eres un redactor para Reddit especializado en el Real Racing Club. "
        "Devuelve un JSON con dos claves: title y body. "
        "El título debe ser claro, breve y natural para Reddit. "
        "El body debe resumir la noticia en español, con tono natural, sin inventar datos, "
        "incluyendo al final la fuente original con su URL."
    )

    user_prompt = f"""
Fuente: {item.source}
Título original: {item.title}
URL: {item.url}
Resumen extraído: {item.summary}
Fecha: {item.published_at}
"""

    payload = {
        "model": settings.groq_model,
        "temperature": 0.4,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {settings.groq_api_key}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=45,
    )
    response.raise_for_status()
    content = response.json()["choices"][0]["message"]["content"]

    import json
    data = json.loads(content)
    return data["title"], data["body"]