"""Собирает готовый сайт в папку site - одной командой.

Запуск:  python3 build_site.py
Потом открой site/index.html в браузере. Папку site можно выкладывать в интернет.
"""
import html
import json
import shutil
from pathlib import Path

HERE = Path(__file__).parent                         # папка, где лежит эта программа
SOURCE = HERE.parent / "20_images"                   # здесь лежат tree.json и папка img
DATA = SOURCE / "tree.json"
SITE = HERE / "site"                                 # сюда собираем сайт
IMAGES = ""                                          # в готовом сайте папка img лежит рядом со страницей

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
        text = text + indent + f'  <img src="{html.escape(source)}" alt="{html.escape(node["ru"])}">\n'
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


# 1. Страница: вставляем дерево в заготовку.
SITE.mkdir(exist_ok=True)
template = (HERE / "template.html").read_text(encoding="utf-8")
page = template.replace("<!-- TREE -->\n", make_item(0, 1))   # узел 0 - корень нашего дерева
(SITE / "index.html").write_text(page, encoding="utf-8")

# 2. Данные для JavaScript.
text = json.dumps(data, ensure_ascii=False, indent=1)
with open(SITE / "data.js", "w", encoding="utf-8") as file:
    file.write("// Этот файл создан программой build_site.py. Руками его не правят.\n")
    file.write("window.TREE = " + text + ";\n")

# 3. Файлы, которые мы написали руками, копируем как есть.
for name in ["style.css", "family.js", "app.js", "check.html", "check.js"]:
    shutil.copy(HERE / name, SITE / name)

# 4. Картинки наших животных.
(SITE / "img").mkdir(exist_ok=True)
picture_count = 0
for node in nodes:
    if node["kind"] == "leaf" and node["img"] is not None:
        shutil.copy(SOURCE / node["img"]["file"], SITE / node["img"]["file"])
        picture_count = picture_count + 1

print("Сайт собран в папке site")
print("Строк в index.html:", len(page.splitlines()))
print("Картинок:", picture_count)
print("В папке site лежит:")
for path in sorted(SITE.iterdir()):                  # всё, что лежит прямо в папке site
    print("  ", path.name)
