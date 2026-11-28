"""Наш модуль для разговора с базой Open Tree of Life.

Все запросы к серверу идут через одну функцию ask().
Ответы сервера сохраняются в папке cache: второй раз тот же вопрос
серверу не задаётся - ответ читается из файла.
"""
import hashlib
import html
import json
import sys
import time
from pathlib import Path

import requests

API = "https://api.opentreeoflife.org/v3/"
CACHE = Path(__file__).parent / "cache"      # папка cache рядом с этим файлом


def cache_path(key):
    """По тексту вопроса строит путь к файлу, где лежит (или будет лежать) ответ."""
    fingerprint = hashlib.sha1(key.encode("utf-8")).hexdigest()
    return CACHE / (fingerprint + ".json")


def cache_load(key):
    """Возвращает сохранённый ответ на вопрос key. Если его нет - None."""
    path = cache_path(key)
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def cache_save(key, data):
    """Сохраняет ответ data на вопрос key в файл."""
    CACHE.mkdir(exist_ok=True)               # создаём папку, если её ещё нет
    text = json.dumps(data, ensure_ascii=False)
    cache_path(key).write_text(text, encoding="utf-8")


def ask_server(method, question):
    """Отправляет вопрос серверу и возвращает ответ - словарь Python."""
    try:
        response = requests.post(API + method, json=question, timeout=30)
    except requests.exceptions.RequestException as error:
        sys.exit(f"Не получилось связаться с сервером: {error}")

    if response.status_code != 200:
        sys.exit(f"Сервер ответил кодом {response.status_code}: {response.text}")

    return response.json()


def ask(method, question):
    """Возвращает ответ на вопрос: из кэша, а если там нет - с сервера.

    method   - какой метод API вызвать, например "taxonomy/taxon_info"
    question - словарь с вопросом, например {"ott_id": 124230}
    """
    key = method + " " + json.dumps(question, sort_keys=True)

    data = cache_load(key)
    if data is not None:
        return data                          # ответ уже есть - сервер не беспокоим

    data = ask_server(method, question)
    cache_save(key, data)
    time.sleep(0.2)                          # пауза, чтобы не засыпать сервер запросами
    return data


def pick_match(matches):
    """Выбирает из списка совпадений одно. Если список пуст - возвращает None."""
    if len(matches) == 0:
        return None                      # в базе нет такого названия

    for match in matches:
        if not match["is_synonym"]:
            return match["taxon"]        # название действующее - берём его

    return matches[0]["taxon"]           # остались только синонимы - берём первый


def find_taxa(names):
    """Ищет сразу много латинских названий одним запросом.

    Возвращает словарь: название -> данные организма.
    Названий, которых нет в базе, в словаре не будет.
    """
    data = ask("tnrs/match_names", {"names": names, "do_approximate_matching": False})
    taxa = {}
    for result in data["results"]:
        taxon = pick_match(result["matches"])
        if taxon is not None:
            taxa[result["name"]] = taxon
    return taxa


def find_taxon(name):
    """Ищет один организм по латинскому названию. Не нашёлся - возвращает None."""
    taxa = find_taxa([name])
    return taxa.get(name)


def get_lineage(ott_id):
    """Возвращает родословную: список узлов от самого организма до корня дерева.

    Каждый узел - словарь. Первый в списке - сам организм, последний - корень.
    """
    data = ask("tree_of_life/node_info", {"ott_id": ott_id, "include_lineage": True})
    ancestors = data["lineage"]          # список предков: от ближайшего до корня
    return [data] + ancestors            # ставим сам организм в начало списка


def node_name(node):
    """Название узла. Если учёные не дали узлу названия - пустая строка."""
    if "taxon" in node:
        return node["taxon"]["name"]
    return ""


def study_ids(node):
    """Номера исследований, которые подтверждают узел. Возвращает множество."""
    ids = set()
    for key in node.get("supported_by", {}):
        if "@" in key:                       # ключ вида "pg_2647@tree6169": исследование@дерево
            ids.add(key.split("@")[0])
    return ids


def get_study(study_id):
    """Сведения об исследовании: год, описание статьи, ссылка. Нет данных - None."""
    question = {"property": "ot:studyId", "value": study_id, "verbose": True}
    data = ask("studies/find_studies", question)
    for study in data["matched_studies"]:
        if study["ot:studyId"] == study_id and study.get("ot:studyYear"):
            return {
                "year": int(study["ot:studyYear"]),
                "ref": html.unescape(study.get("ot:studyPublicationReference", "")).strip(),
                "url": study.get("ot:studyPublication", ""),
            }
    return None
