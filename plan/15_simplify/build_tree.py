"""Склеивает родословные наших животных в одно дерево и печатает его без лишних узлов."""
import sys

from otol import find_taxa, get_lineage, node_name
from tables import read_table

rows = read_table("animals.tsv")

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


def show(node_id, depth):
    """Печатает узел node_id и всё, что растёт из него. depth - глубина (отступ)."""
    # Пропускаем «проходные» узлы: у которых ровно один ребёнок.
    while len(children.get(node_id, [])) == 1:
        node_id = children[node_id][0]

    if node_id in leaves:
        label = "* " + leaves[node_id]
    else:
        label = node_name(raw[node_id]) or "(ветвь без названия)"
    print("    " * depth + label)

    for child_id in children.get(node_id, []):
        show(child_id, depth + 1)


# Корень - единственный узел, у которого нет родителя.
for node_id in raw:
    if node_id not in parent:
        root = node_id

show(root, 0)
