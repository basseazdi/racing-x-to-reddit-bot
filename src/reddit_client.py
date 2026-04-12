import praw
from src.config import settings


def get_reddit():
    return praw.Reddit(
        client_id=settings.reddit_client_id,
        client_secret=settings.reddit_client_secret,
        username=settings.reddit_username,
        password=settings.reddit_password,
        user_agent=settings.reddit_user_agent,
    )


def submit_text_post(title: str, body: str):
    reddit = get_reddit()
    subreddit = reddit.subreddit(settings.reddit_subreddit)
    return subreddit.submit(title=title, selftext=body)