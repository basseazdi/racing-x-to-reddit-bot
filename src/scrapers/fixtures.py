from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from src.models import MatchInfo
from src.config import settings


# Esto es un adaptador. La idea es que aquí conectes una API deportiva
# o una fuente estable de calendario/resultados.
# Ejemplo de retorno esperado.
def fetch_matches() -> list[MatchInfo]:
    tz = ZoneInfo(settings.timezone)

    # Sustituir por datos reales de una API o scraping fiable.
    # Mientras tanto, esta función puede leer de un JSON manual si quieres.
    return [
        MatchInfo(
            match_id="example-1",
            competition="LaLiga Hypermotion",
            home_team="Racing Club Ferrol",
            away_team="Real Racing Club",
            kickoff=datetime.now(tz) + timedelta(days=2),
            venue="A Malata",
            status="scheduled",
        )
    ]