import requests
from bs4 import BeautifulSoup
from datetime import datetime
from src.models import NewsItem

URL = "https://www.realracingclub.es/noticias?category=primer-equipo"


def fetch_official_news() -> list[NewsItem]:
    response = requests.get(URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")
    items: list[NewsItem] = []

    for a in soup.select("a[href*='/noticias/']"):
        href = a.get("href", "").strip()
        title = a.get_text(" ", strip=True)
        if not href or not title or len(title) < 12:
            continue

        if href.startswith("/"):
            href = f"https://www.realracingclub.es{href}"

        parent = a.parent
        text = parent.get_text(" ", strip=True) if parent else ""

        items.append(
            NewsItem(
                source="Real Racing Club",
                title=title,
                url=href,
                summary=text,
                published_at=None,
            )
        )

    unique = {}
    for item in items:
        unique[item.url] = item
    return list(unique.values())