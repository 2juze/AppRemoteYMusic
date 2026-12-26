from pathlib import Path
from yandex_music import Client

token = (Path.home() / ".pc_music_remote_token").read_text().strip()
client = Client(token).init()

print("Подключение успешно!")
print("Аккаунт:", client.me.account.login)

print("Запрашиваю список треков...")
try:
    tracks = client.users_likes_tracks()
    print("Количество треков:", len(tracks))
except Exception as error:
    print("Ошибка:", type(error).__name__, str(error))