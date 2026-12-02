import os
import json
import urllib.request
import ssl
import certifi
import urllib.error

TOKEN = os.environ.get("MAX_BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не задан секрет MAX_BOT_TOKEN в GitHub")

url = "https://platform-api2.max.ru/updates?limit=100"

request = urllib.request.Request(
    url,
    headers={"Authorization": TOKEN},
    method="GET"
)

try:
    with urllib.request.urlopen(
    request,
    timeout=30,
    context=ssl.create_default_context(cafile=certifi.where())
) as response:
        data = json.loads(response.read().decode("utf-8"))

    updates = data.get("updates", [])

    if not updates:
        print("Новых событий нет. Напишите любое сообщение в группу MAX и повторите запуск.")
    else:
        for update in updates:
            print(json.dumps(update, ensure_ascii=False, indent=2))

except urllib.error.HTTPError as error:
    print("Ошибка MAX API:", error.code)
    print(error.read().decode("utf-8"))
    raise
