from pathlib import Path
from yandex_music import Client


TOKEN_FILE = Path.home() / ".pc_music_remote_token"


def get_token():
    if not TOKEN_FILE.exists():
        raise FileNotFoundError("Файл токена не найден")

    token = TOKEN_FILE.read_text(encoding="utf-8").strip()

    if not token:
        raise ValueError("Файл токена пуст")

    return token


def connect():
    token = get_token()
    return Client(token).init()