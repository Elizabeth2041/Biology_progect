"""Родство по нашему собственному дереву из файла tree.json.

Интернет здесь не нужен: всё, что надо, уже лежит в файле.
"""
import json


def load_tree(filename):
    """Читает файл с деревом и возвращает список узлов."""
    with open(filename, encoding="utf-8") as file:
        data = json.load(file)
    return data["nodes"]


def path_to_root(nodes, index):
    """Путь от узла до корня: список номеров узлов, начиная с самого узла."""
    path = []
    while index is not None:
        path.append(index)
        index = nodes[index]["parent"]
    return path


def common_ancestor(nodes, a, b):
    """Номер последнего общего предка узлов a и b."""
    seen = set(path_to_root(nodes, a))
    for index in path_to_root(nodes, b):
        if index in seen:
            return index


def named_clade(nodes, index):
    """Ближайшая клада с названием: сам узел или кто-то выше него."""
    while nodes[index]["lat"] == "":
        index = nodes[index]["parent"]
    return nodes[index]


def find_leaf(nodes, text):
    """Ищет наше животное, в русском названии которого встречается text."""
    for node in nodes:
        if node["kind"] == "leaf" and text.lower() in node["ru"].lower():
            return node["id"]
    return None


def closer(nodes, a, b, c):
    """К кому ближе a: к b или к c? Возвращает номер более близкого или None."""
    path = path_to_root(nodes, a)
    steps_b = path.index(common_ancestor(nodes, a, b))
    steps_c = path.index(common_ancestor(nodes, a, c))
    if steps_b < steps_c:
        return b
    if steps_c < steps_b:
        return c
    return None
