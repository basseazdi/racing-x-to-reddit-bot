from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    reddit_client_id: str
    reddit_client_secret: str
    reddit_username: str
    reddit_password: str
    reddit_user_agent: str
    reddit_subreddit: str
    groq_api_key: str
    groq_model: str = "llama-3.3-70b-versatile"
    timezone: str = "Europe/Madrid"
    state_file: str = "data/state.json"
    football_api_key: str | None = None
    football_api_base: str | None = None


settings = Settings(
    reddit_client_id=os.getenv("REDDIT_CLIENT_ID", ""),
    reddit_client_secret=os.getenv("REDDIT_CLIENT_SECRET", ""),
    reddit_username=os.getenv("REDDIT_USERNAME", ""),
    reddit_password=os.getenv("REDDIT_PASSWORD", ""),
    reddit_user_agent=os.getenv("REDDIT_USER_AGENT", "RacingNewsBot/1.0"),
    reddit_subreddit=os.getenv("REDDIT_SUBREDDIT", ""),
    groq_api_key=os.getenv("GROQ_API_KEY", ""),
    groq_model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
    timezone=os.getenv("TIMEZONE", "Europe/Madrid"),
    state_file=os.getenv("STATE_FILE", "data/state.json"),
    football_api_key=os.getenv("FOOTBALL_API_KEY"),
    football_api_base=os.getenv("FOOTBALL_API_BASE"),
)