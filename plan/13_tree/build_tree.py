"""Склеивает родословные наших животных в одно дерево."""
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
total = 0       # сколько узлов во всех родословных вместе, с повторами

for latin, russian in rows:
    lineage = get_lineage(taxa[latin]["ott_id"])
    total = total + len(lineage)
    leaves[lineage[0]["node_id"]] = russian

    for i in range(len(lineage)):
        node = lineage[i]
        raw[node["node_id"]] = node
        if i + 1 < len(lineage):                      # у корня родителя нет
            parent[node["node_id"]] = lineage[i + 1]["node_id"]

print("Родословных:", len(leaves))
print("Узлов во всех родословных вместе:", total)
print("Разных узлов в дереве:", len(raw))

# Корень - единственный узел, у которого нет родителя.
roots = []
for node_id in raw:
    if node_id not in parent:
        roots.append(node_id)
print("Корень дерева:", roots, node_name(raw[roots[0]]))

# Проверка: от любого животного можно дойти до корня по словарю parent.
node_id = list(leaves)[0]
steps = 0
while node_id in parent:
    node_id = parent[node_id]
    steps = steps + 1
print("От первого животного до корня шагов:", steps, "- пришли в", node_id)
