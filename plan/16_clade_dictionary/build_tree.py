"""Склеивает родословные наших животных в одно дерево и печатает его с русскими названиями клад."""
import sys

from otol import find_taxa, get_lineage, node_name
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
leaves = {}     # номер узла -> русское название (только для наших животных)

for latin, russian in rows:
    lineage = get_lineage(taxa[latin]["ott_id"])
    leaves[lineage[0]["node_id"]] = russian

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


def label_of(node_id):
    """Подпись узла для печати."""
    if node_id in leaves:
        return "* " + leaves[node_id]
    latin = node_name(raw[node_id])
    if latin in clades:
        russian, description = clades[latin]
        return russian + " [" + latin + "]"
    if latin != "":
        return latin                          # название есть, но в словаре его нет
    return "(ветвь без названия)"


def show(node_id, depth):
    """Печатает узел node_id и всё, что растёт из него. depth - глубина (отступ)."""
    while not is_shown(node_id):              # пропускаем узлы, которые не показываем
        node_id = children[node_id][0]

    print("    " * depth + label_of(node_id))

    for child_id in children.get(node_id, []):
        show(child_id, depth + 1)


# Начинаем не с корня всего дерева жизни, а с клады «Животные».
for node_id in raw:
    if node_name(raw[node_id]) == ROOT_CLADE:
        root = node_id

show(root, 0)
