
from pathlib import Path
from yandex_music import Client

client = Client()

def show_code(code):
    print("Открой:", code.verification_url)
    print("Код:", code.user_code)

try:
    token = client.device_auth(on_code=show_code)

    # Сохраняем токен в домашнюю папку Mac
    token_file = Path.home() / ".pc_music_remote_token"
    token_file.write_text(token.access_token)

    print("\nАвторизация успешна!")
    print("Токен сохранён.")
    print("Путь:", token_file)

except Exception as error:
    print("Ошибка:", type(error).__name__, str(error))
