from src.config import settings
from src.storage import StateStore
from src.scrapers.racinguismo import fetch_racinguismo_news
from src.scrapers.official_racing import fetch_official_news
from src.scrapers.fixtures import fetch_matches
from src.posters.news_poster import post_news_items
from src.posters.match_threads import post_match_threads


def main():
    store = StateStore(settings.state_file)

    news = []
    news.extend(fetch_racinguismo_news())
    news.extend(fetch_official_news())
    post_news_items(news, store)

    matches = fetch_matches()
    post_match_threads(matches, store)


if __name__ == "__main__":
    main()