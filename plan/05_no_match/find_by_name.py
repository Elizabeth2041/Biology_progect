import requests

URL = "https://api.opentreeoflife.org/v3/tnrs/match_names"


def find_taxon(name):
    """Ищет организм по латинскому названию.

    Возвращает словарь с его данными, а если ничего не нашлось - None.
    """
    question = {"names": [name], "do_approximate_matching": False}
    response = requests.post(URL, json=question)
    data = response.json()
    matches = data["results"][0]["matches"]

    if len(matches) == 0:
        return None                      # в базе нет такого названия

    for match in matches:
        if not match["is_synonym"]:
            return match["taxon"]        # название действующее - берём его

    return matches[0]["taxon"]           # остались только синонимы - берём первый


while True:
    name = input("Латинское название (пустая строка - выход): ").strip()
    if name == "":
        break

    taxon = find_taxon(name)
    if taxon is None:
        print("  В базе нет названия", repr(name), "- проверь, нет ли опечатки.")
        continue

    print("  Название в базе:", taxon["name"])
    if taxon["name"].lower() != name.lower():
        print("  Ты ввёл устаревшее название (синоним). Сейчас принято:", taxon["name"])
    print("  Ранг:", taxon["rank"])
    print("  Номер (ott_id):", taxon["ott_id"])
