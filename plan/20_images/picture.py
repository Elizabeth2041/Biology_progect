"""Скачивает картинку одного животного и печатает, кто её автор."""
import requests

ott_id = 124230                              # афалина

response = requests.get(
    "https://www.onezoom.org/API/node_images",
    params={"key": 0, "otts": ott_id},
    timeout=30,
)
print("Адрес запроса:", response.url)
print("Код ответа:", response.status_code)

data = response.json()
row = data["images"][str(ott_id)]
print("Строка с данными:", row)
print("Что в каком столбце:", data["headers"])

url = row[data["headers"]["url"]]
picture = requests.get(url, timeout=60)
print()
print("Код ответа:", picture.status_code)
print("Тип содержимого:", picture.headers["Content-Type"])
print("Размер в байтах:", len(picture.content))
print("Первые байты:", picture.content[:12])

with open("dolphin.jpg", "wb") as file:      # "wb" - запись байтов
    file.write(picture.content)
print("Сохранено в dolphin.jpg")
print("Автор:", row[data["headers"]["rights"]])
print("Лицензия:", row[data["headers"]["licence"]])
