from windows_companion.core.yandex_auth import connect

try:
    client = connect()

    print("Яндекс Музыка подключена!")
    print("Аккаунт:", client.me.account.login)

except Exception as error:
    print("Ошибка:", type(error).__name__, str(error))