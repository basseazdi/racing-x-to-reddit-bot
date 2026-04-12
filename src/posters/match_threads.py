from datetime import datetime, timedelta
from src.reddit_client import submit_text_post
from src.storage import StateStore


def _thread_key(match: MatchInfo, thread_type: str) -> str:
    return f"{match.match_id}:{thread_type}"


def build_pre_match_thread(match: MatchInfo) -> tuple[str, str]:
    title = f"[Pre-Match Thread] {match.home_team} vs {match.away_team}"
    body = (
        f"## Previa del partido\n\n"
        f"**Competición:** {match.competition}\n"
        f"**Estadio:** {match.venue or 'Por confirmar'}\n"
        f"**Inicio:** {match.kickoff.strftime('%d/%m/%Y %H:%M')}\n\n"
        f"Espacio para hablar de la previa, posible once, bajas, claves del partido y sensaciones antes del encuentro.\n"
    )
    return title, body


def build_match_thread(match: MatchInfo) -> tuple[str, str]:
    title = f"[Match Thread] {match.home_team} vs {match.away_team}"
    body = (
        f"## Partido en directo\n\n"
        f"**Competición:** {match.competition}\n"
        f"**Estadio:** {match.venue or 'Por confirmar'}\n"
        f"**Hora:** {match.kickoff.strftime('%d/%m/%Y %H:%M')}\n\n"
        f"Usad este hilo para comentar el partido en directo.\n"
    )
    return title, body


def build_post_match_thread(match: MatchInfo) -> tuple[str, str]:
    score = "-"
    if match.home_score is not None and match.away_score is not None:
        score = f"{match.home_score}-{match.away_score}"

    title = f"[Post-Match Thread] {match.home_team} {score} {match.away_team}"
    body = (
        f"## Post partido\n\n"
        f"**Competición:** {match.competition}\n"
        f"**Resultado:** {score}\n"
        f"**Estadio:** {match.venue or 'Por confirmar'}\n\n"
        f"Análisis, sensaciones, jugadores destacados, decisiones arbitrales y lectura del resultado.\n"
    )
    return title, body


def post_match_threads(matches: list[MatchInfo], store: StateStore):
    now = datetime.now(ZoneInfo(settings.timezone))

    for match in matches:
        pre_key = _thread_key(match, "pre")
        live_key = _thread_key(match, "live")
        post_key = _thread_key(match, "post")

        if now >= match.kickoff - timedelta(hours=24) and now < match.kickoff - timedelta(hours=23):
            if not store.has_match_event(pre_key):
                title, body = build_pre_match_thread(match)
                submit_text_post(title, body)
                store.add_match_event(pre_key)

        if now >= match.kickoff - timedelta(hours=2) and now < match.kickoff - timedelta(hours=1):
            if not store.has_match_event(live_key):
                title, body = build_match_thread(match)
                submit_text_post(title, body)
                store.add_match_event(live_key)

        if match.status == "finished":
            if not store.has_match_event(post_key):
                title, body = build_post_match_thread(match)
                submit_text_post(title, body)
                store.add_match_event(post_key)