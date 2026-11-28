"""Делает из нашего дерева веб-страницу index.html.

Ветви дерева сворачиваются и разворачиваются, у животных есть картинки.

Запуск:  python3 make_page.py
Потом открой файл index.html в браузере.
"""
import html
import json
from pathlib import Path

HERE = Path(__file__).parent                         # папка, где лежит эта программа
DATA = HERE.parent / "20_images" / "tree.json"       # дерево из шага 20
IMAGES = "../20_images/"                             # где лежит папка img, если смотреть от страницы

with open(DATA, encoding="utf-8") as file:
    data = json.load(file)
nodes = data["nodes"]
studies = data["studies"]

# Словарь «дети»: номер узла -> список номеров его детей (как в шаге 14).
children = {}
for node in nodes:
    parent_index = node["parent"]
    if parent_index is not None:
        if parent_index not in children:
            children[parent_index] = []
        children[parent_index].append(node["id"])


def label_of(node):
    """Подпись узла. Латинское название - курсивом, как принято в биологии."""
    latin = "<i>" + html.escape(node["lat"]) + "</i>"
    if node["ru"] != "":
        return html.escape(node["ru"]) + " [" + latin + "]"
    if node["lat"] != "":
        return latin
    return "ветвь без названия"


def make_leaf(node, indent):
    """HTML-текст животного: картинка, название, ссылка, подпись к картинке."""
    text = indent + "<li>\n"
    if node["img"] is not None:
        source = IMAGES + node["img"]["file"]
        text = text + indent + f'  <img src="{html.escape(source)}" alt="{html.escape(node["ru"])}" width="80">\n'
    text = text + indent + "  " + label_of(node) + "\n"
    address = "https://www.onezoom.org/life/@=" + str(node["ott"]) + "?lang=ru"
    text = text + indent + f'  <a href="{address}">посмотреть на OneZoom</a>\n'
    if node["img"] is not None:
        credit = "Фото: " + node["img"]["rights"] + ". " + node["img"]["licence"]
        text = text + indent + "  <br><small>" + html.escape(credit) + "</small>\n"
    text = text + indent + "</li>\n"
    return text


def make_study_links(node):
    """Ссылки на научные работы, которые подтверждают кладу. Работ нет - пустая строка."""
    if len(node["studies"]) == 0:
        return ""
    text = "<p>Подтверждают работы:"
    for study_id in node["studies"]:
        study = studies[study_id]
        address = html.escape(study["url"])
        title = html.escape(study["ref"])            # полное описание статьи - во всплывающей подсказке
        text = text + f' <a href="{address}" title="{title}">{study["year"]}</a>'
    return text + "</p>"


def make_clade(index, depth):
    """HTML-текст клады: название, пояснение, работы и список её детей."""
    node = nodes[index]
    indent = "  " * depth
    text = indent + "<li>\n"
    text = text + indent + "  <details open>\n"
    text = text + indent + "    <summary>" + label_of(node) + "</summary>\n"
    if node["desc"] != "":
        text = text + indent + "    <p>" + html.escape(node["desc"]) + "</p>\n"
    study_links = make_study_links(node)
    if study_links != "":
        text = text + indent + "    " + study_links + "\n"
    text = text + indent + "    <ul>\n"
    for child_index in children.get(index, []):
        text = text + make_item(child_index, depth + 3)       # рекурсия
    text = text + indent + "    </ul>\n"
    text = text + indent + "  </details>\n"
    text = text + indent + "</li>\n"
    return text


def make_item(index, depth):
    """Возвращает HTML-текст узла и всего, что растёт из него."""
    node = nodes[index]
    if node["kind"] == "leaf":
        return make_leaf(node, "  " * depth)
    return make_clade(index, depth)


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
<p>Щёлкни по названию клады, чтобы раскрыть или свернуть ветвь.</p>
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
