from yandex_music import Client
import os

token = os.getenv("YANDEX_TOKEN")

if not token:
    print("Не найден YANDEX_TOKEN")
    raise SystemExit(1)

client = Client(token).init()

account = client.account_status()

print("Подключение успешно!")
print("Аккаунт:", account.account.login)

likes = client.users_likes_tracks()

print("Количество треков в избранном:",
      len(likes.tracks))
