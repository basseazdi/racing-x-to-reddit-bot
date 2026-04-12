import requests
from bs4 import BeautifulSoup
from datetime import datetime
from src.models import NewsItem

BASE_URL = "https://www.racinguismo.com/search/label/%C3%9Altimas%20noticias"


def fetch_racinguismo_news() -> list[NewsItem]:
    response = requests.get(BASE_URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")
    items: list[NewsItem] = []

    for article in soup.select("article"):
        a = article.select_one("h2 a, h3 a, .entry-title a")
        if not a or not a.get("href"):
            continue

        title = a.get_text(" ", strip=True)
        url = a["href"].strip()

        excerpt_el = article.select_one(".entry-content, .post-excerpt, p")
        summary = excerpt_el.get_text(" ", strip=True) if excerpt_el else ""

        time_el = article.select_one("time")
        published_at = None
        if time_el and time_el.get("datetime"):
            try:
                published_at = datetime.fromisoformat(time_el["datetime"].replace("Z", "+00:00"))
            except ValueError:
                published_at = None

        items.append(
            NewsItem(
                source="Racinguismo",
                title=title,
                url=url,
                summary=summary,
                published_at=published_at,
            )
        )

    unique = {}
    for item in items:
        unique[item.url] = item
    return list(unique.values())