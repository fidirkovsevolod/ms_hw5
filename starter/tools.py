import json
from pathlib import Path

SCHEDULE = json.loads(Path(__file__).with_name("schedule.json").read_text(encoding="utf-8"))


def ping() -> str:
    """Проверить связь с сервером"""
    return "pong"


def lookup_club_room(club_id: str) -> str:
    """Найти аудиторию клуба по точному идентификатору"""
    k = 0
    for x in SCHEDULE:
        if x["club_id"] == club_id:
            k = 1
            break
    if k == 1:
        return x["room"]
    return "Клуб не найден"
