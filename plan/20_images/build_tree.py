"""Собирает наше дерево и сохраняет его в файл tree.json.

Запуск:  python3 build_tree.py
"""
import json
import sys

from onezoom import download_image, get_image_info
from otol import ask, find_taxa, get_lineage, get_study, node_name, study_ids
from tables import read_table

ROOT_CLADE = "Metazoa"                   # с какой клады начинать наше дерево

rows = read_table("animals.tsv")

clades = {}     # словарь клад: латинское название -> (русское название, пояснение)
for latin, russian, description in read_table("clades.tsv"):
    clades[latin] = (russian, description)

latin_names = []
for latin, russian in rows:
    latin_names.append(latin)
taxa = find_taxa(latin_names)

for latin in latin_names:
    if latin not in taxa:
        sys.exit(f"В базе нет названия {latin} - исправь его в animals.tsv")

raw = {}        # номер узла -> все данные узла, как их прислал сервер
parent = {}     # номер узла -> номер его родителя
leaves = {}     # номер узла -> (латинское название, русское название) наших животных

for latin, russian in rows:
    lineage = get_lineage(taxa[latin]["ott_id"])
    leaves[lineage[0]["node_id"]] = (latin, russian)

    for i in range(len(lineage)):
        node = lineage[i]
        raw[node["node_id"]] = node
        if i + 1 < len(lineage):                      # у корня родителя нет
            parent[node["node_id"]] = lineage[i + 1]["node_id"]

# Словарь «наоборот»: номер узла -> список номеров его детей.
children = {}
for child_id in parent:
    parent_id = parent[child_id]
    if parent_id not in children:
        children[parent_id] = []
    children[parent_id].append(child_id)


def is_shown(node_id):
    """Нужно ли показывать узел: это наш вид, точка ветвления или клада из словаря."""
    if node_id in leaves:
        return True
    if len(children.get(node_id, [])) > 1:
        return True
    return node_name(raw[node_id]) in clades


tree = []       # готовое дерево: список узлов, каждый узел - словарь


def add_node(node_id, parent_index):
    """Добавляет узел в список tree и возвращает его номер в этом списке."""
    node = {"id": len(tree), "parent": parent_index, "otol": node_id}
    if node_id in leaves:
        latin, russian = leaves[node_id]
        node["kind"] = "leaf"                 # лист - наше животное
        node["lat"] = latin
        node["ru"] = russian
        node["ott"] = raw[node_id]["taxon"]["ott_id"]
    else:
        latin = node_name(raw[node_id])
        node["kind"] = "clade"                # клада - точка ветвления или клада из словаря
        node["lat"] = latin
        node["ru"] = ""
        node["desc"] = ""
        if latin in clades:
            russian, description = clades[latin]
            node["ru"] = russian
            node["desc"] = description
    tree.append(node)
    return node["id"]


def build(node_id, parent_index):
    """Переносит в tree узел node_id и всё, что растёт из него."""
    while not is_shown(node_id):              # пропускаем узлы, которые не показываем
        node_id = children[node_id][0]

    index = add_node(node_id, parent_index)

    for child_id in children.get(node_id, []):
        build(child_id, index)


# Начинаем не с корня всего дерева жизни, а с клады «Животные».
for node_id in raw:
    if node_name(raw[node_id]) == ROOT_CLADE:
        root = node_id

build(root, None)                             # у корня родителя нет: None

# Исследования: какие научные работы подтверждают каждую кладу.
studies = {}    # номер исследования -> сведения о нём
for node in tree:
    if node["kind"] != "clade":
        continue
    node["studies"] = []
    node["year"] = None                       # год самой свежей работы; None - работ нет
    for study_id in sorted(study_ids(raw[node["otol"]])):
        if study_id not in studies:
            study = get_study(study_id)
            if study is None:
                continue                      # у работы нет года - не учитываем её
            studies[study_id] = study
        node["studies"].append(study_id)
        year = studies[study_id]["year"]
        if node["year"] is None or year > node["year"]:
            node["year"] = year

# Картинки: для каждого нашего животного - файл, автор и лицензия.
picture_count = 0
for node in tree:
    if node["kind"] != "leaf":
        continue
    node["img"] = None                        # None - картинки нет
    info = get_image_info(node["ott"])
    if info is not None:
        node["img"] = {
            "file": download_image(info["url"], node["ott"]),
            "rights": info["rights"],
            "licence": info["licence"],
        }
        picture_count = picture_count + 1

# Сведения о версии базы - тот самый запрос из шагов 1 и 2.
about = ask("tree_of_life/about", {})

data = {
    "meta": {
        "source": "Open Tree of Life",
        "version": about["synth_id"],
        "version_date": about["date_created"][:10],
    },
    "nodes": tree,
    "studies": studies,
}

with open("tree.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=1)

leaf_count = 0
clade_count = 0
unnamed_count = 0
for node in tree:
    if node["kind"] == "leaf":
        leaf_count = leaf_count + 1
    else:
        clade_count = clade_count + 1
        if node["lat"] == "":
            unnamed_count = unnamed_count + 1

print("Дерево сохранено в tree.json")
print("Видов:", leaf_count)
print("Клад:", clade_count, "- из них без названия:", unnamed_count)
print("Исследований:", len(studies))
print("Картинок:", picture_count)
print("Версия базы:", about["synth_id"], "от", about["date_created"][:10])
