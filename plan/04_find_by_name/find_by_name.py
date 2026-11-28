import requests

URL = "https://api.opentreeoflife.org/v3/tnrs/match_names"


def find_taxon(name):
    """Ищет организм по латинскому названию и возвращает словарь с его данными."""
    question = {"names": [name]}
    response = requests.post(URL, json=question)
    data = response.json()
    first_result = data["results"][0]       # ответ на первое (и единственное) название
    first_match = first_result["matches"][0]  # первое совпадение
    return first_match["taxon"]


name = input("Латинское название: ")
taxon = find_taxon(name)

print("Название в базе:", taxon["name"])
print("Ранг:", taxon["rank"])
print("Номер (ott_id):", taxon["ott_id"])
