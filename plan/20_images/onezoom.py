"""Картинки животных из проекта OneZoom.

У OneZoom свой API. В отличие от Open Tree of Life, он принимает запросы
методом GET, а параметры вопроса записываются прямо в адрес.
"""
import sys
import time
from pathlib import Path

import requests

from otol import cache_load, cache_save

API = "https://www.onezoom.org/API/node_images"
IMG = Path(__file__).parent / "img"          # папка img рядом с этим файлом


def clean(text):
    """Убирает из текста невидимые служебные символы и пробелы по краям."""
    result = ""
    for symbol in text:
        if symbol.isprintable():
            result = result + symbol
    return result.strip()


def get_image_info(ott_id):
    """Сведения о картинке организма: адрес, автор, лицензия. Нет картинки - None."""
    key = "onezoom node_images " + str(ott_id)
    data = cache_load(key)
    if data is None:
        try:
            response = requests.get(API, params={"key": 0, "otts": ott_id}, timeout=30)
        except requests.exceptions.RequestException as error:
            sys.exit(f"Не получилось связаться с сервером OneZoom: {error}")
        if response.status_code != 200:
            sys.exit(f"OneZoom ответил кодом {response.status_code}: {response.text}")
        data = response.json()
        cache_save(key, data)
        time.sleep(0.2)

    row = data["images"].get(str(ott_id))    # список: [название, адрес, автор, лицензия, оценка]
    if row is None:
        return None
    column = data["headers"]                 # словарь: что в каком столбце лежит
    return {
        "url": row[column["url"]],
        "rights": clean(row[column["rights"]]),
        "licence": clean(row[column["licence"]]),
    }


def download_image(url, ott_id):
    """Скачивает картинку в папку img. Возвращает имя файла, например "img/124230.jpg"."""
    IMG.mkdir(exist_ok=True)
    path = IMG / (str(ott_id) + ".jpg")
    if not path.exists():                    # уже скачана - второй раз не качаем
        try:
            response = requests.get(url, timeout=60)
        except requests.exceptions.RequestException as error:
            sys.exit(f"Не получилось скачать картинку: {error}")
        if response.status_code != 200:
            sys.exit(f"Картинка не скачалась, код {response.status_code}: {url}")
        path.write_bytes(response.content)   # content - ответ в виде байтов, а не текста
        time.sleep(0.2)
    return "img/" + path.name
