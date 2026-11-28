"""Наш модуль для разговора с базой Open Tree of Life.

Все запросы к серверу идут через одну функцию ask().
Поэтому проверять ошибки нужно только в одном месте - здесь.
"""
import sys

import requests

API = "https://api.opentreeoflife.org/v3/"


def ask(method, question):
    """Отправляет вопрос серверу и возвращает ответ - словарь Python.

    method   - какой метод API вызвать, например "taxonomy/taxon_info"
    question - словарь с вопросом, например {"ott_id": 124230}
    """
    try:
        response = requests.post(API + method, json=question, timeout=30)
    except requests.exceptions.RequestException as error:
        sys.exit(f"Не получилось связаться с сервером: {error}")

    if response.status_code != 200:
        sys.exit(f"Сервер ответил кодом {response.status_code}: {response.text}")

    return response.json()


def find_taxon(name):
    """Ищет организм по латинскому названию.

    Возвращает словарь с его данными, а если ничего не нашлось - None.
    """
    data = ask("tnrs/match_names", {"names": [name], "do_approximate_matching": False})
    matches = data["results"][0]["matches"]

    if len(matches) == 0:
        return None                      # в базе нет такого названия

    for match in matches:
        if not match["is_synonym"]:
            return match["taxon"]        # название действующее - берём его

    return matches[0]["taxon"]           # остались только синонимы - берём первый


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
