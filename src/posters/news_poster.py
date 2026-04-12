from src.groq_client import generate_reddit_post_from_news
from src.reddit_client import submit_text_post
from src.storage import StateStore
from src.models import NewsItem


def post_news_items(items: list[NewsItem], store: StateStore):
    for item in sorted(items, key=lambda x: x.published_at or 0):
        if store.has_news_url(item.url):
            continue

        title, body = generate_reddit_post_from_news(item)
        submit_text_post(title=title, body=body)
        store.add_news_url(item.url)