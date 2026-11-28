"""Делает из нашего дерева веб-страницу index.html.

Запуск:  python3 make_page.py
Потом открой файл index.html в браузере.
"""
import html
import json
from pathlib import Path

HERE = Path(__file__).parent                         # папка, где лежит эта программа
DATA = HERE.parent / "20_images" / "tree.json"       # дерево из шага 20

with open(DATA, encoding="utf-8") as file:
    data = json.load(file)
nodes = data["nodes"]

# Словарь «дети»: номер узла -> список номеров его детей (как в шаге 14).
children = {}
for node in nodes:
    parent_index = node["parent"]
    if parent_index is not None:
        if parent_index not in children:
            children[parent_index] = []
        children[parent_index].append(node["id"])


def label_of(node):
    """Подпись узла."""
    if node["ru"] != "":
        return node["ru"] + " [" + node["lat"] + "]"
    if node["lat"] != "":
        return node["lat"]
    return "ветвь без названия"


def make_item(index, depth):
    """Возвращает HTML-текст узла и всего, что растёт из него."""
    node = nodes[index]
    indent = "  " * depth
    text = indent + "<li>" + html.escape(label_of(node))

    kids = children.get(index, [])
    if len(kids) > 0:
        text = text + "\n" + indent + "  <ul>\n"
        for child_index in kids:
            text = text + make_item(child_index, depth + 2)   # рекурсия
        text = text + indent + "  </ul>\n" + indent

    text = text + "</li>\n"
    return text


leaf_count = 0
clade_count = 0
for node in nodes:
    if node["kind"] == "leaf":
        leaf_count = leaf_count + 1
    else:
        clade_count = clade_count + 1

page_top = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Дерево родства животных</title>
</head>
<body>
<h1>Дерево родства животных</h1>
<p>Видов: {leaf_count}. Клад: {clade_count}. Версия базы: {html.escape(data["meta"]["version"])}.</p>
<ul>
"""

page_bottom = """</ul>
</body>
</html>
"""

page = page_top + make_item(0, 1) + page_bottom      # узел 0 - корень нашего дерева

with open(HERE / "index.html", "w", encoding="utf-8") as file:
    file.write(page)

print("Страница записана в index.html")
print("Строк в файле:", len(page.splitlines()))
