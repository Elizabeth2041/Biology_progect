"""Родство: функции, которые сравнивают родословные.

Здесь нет ни одного запроса к серверу - только работа со списками.
"""
from otol import node_name


def steps_to_common(lineage_a, lineage_b):
    """Сколько шагов вверх от A до первого узла, который есть и в родословной B."""
    ids_b = set()
    for node in lineage_b:
        ids_b.add(node["node_id"])

    for i in range(len(lineage_a)):
        if lineage_a[i]["node_id"] in ids_b:
            return i


def named_clade(lineage, start):
    """Ближайший узел с названием, начиная с шага start и выше."""
    for i in range(start, len(lineage)):
        if node_name(lineage[i]) != "":
            return lineage[i]


def common_clade(lineage_a, lineage_b):
    """Самая маленькая названная клада, в которую входят и A, и B."""
    steps = steps_to_common(lineage_a, lineage_b)
    return named_clade(lineage_a, steps)
