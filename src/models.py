from dataclasses import dataclass
from datetime import datetime


@dataclass
class NewsItem:
    source: str
    title: str
    url: str
    summary: str
    published_at: datetime | None
    image_url: str | None = None


@dataclass
class MatchInfo:
    match_id: str
    competition: str
    home_team: str
    away_team: str
    kickoff: datetime
    venue: str | None
    status: str
    home_score: int | None = None
    away_score: int | None = None