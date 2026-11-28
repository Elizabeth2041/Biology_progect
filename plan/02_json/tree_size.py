import requests

url = "https://api.opentreeoflife.org/v3/tree_of_life/about"
response = requests.post(url)

data = response.json()          # текст ответа превращается в словарь Python

print("Тип данных:", type(data))
print("Ключи словаря:", list(data.keys()))
print()

version = data["synth_id"]
studies = data["num_source_studies"]
root = data["root"]              # это тоже словарь - словарь внутри словаря
tips = root["num_tips"]
root_name = root["taxon"]["name"]

print("Версия дерева:", version)
print("Листьев в дереве:", tips)
print("Корень дерева:", root_name)
print("Научных работ, из которых собрано дерево:", studies)
