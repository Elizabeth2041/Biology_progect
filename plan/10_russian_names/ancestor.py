"""Сервис «Общий предок», версия для терминала.

Вводим по-русски двух животных из файла animals.tsv -
программа называет ближайшую названную кладу, в которую входят оба.
"""
from kinship import common_clade
from otol import find_taxon, get_lineage, node_name


def read_table(filename):
    """Читает таблицу из текстового файла.

    Возвращает список строк таблицы; каждая строка - список столбцов.
    """
    rows = []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "" or line.startswith("#"):
                continue                     # пустые строки и комментарии пропускаем
            rows.append(line.split("\t"))
    return rows


def choose(animals, text):
    """Ищет животное, в русском названии которого встречается text."""
    for russian in animals:
        if text.lower() in russian.lower():
            return russian
    return None


def ask_animal(animals, prompt):
    """Спрашивает название, пока не получит животное из нашего списка."""
    while True:
        text = input(prompt).strip()
        russian = choose(animals, text)
        if text != "" and russian is not None:
            return russian
        print("  Такого животного в списке нет. Есть:", ", ".join(animals))


animals = {}                                 # словарь: русское название -> латинское
for latin, russian in read_table("animals.tsv"):
    animals[russian] = latin
print("Животных в списке:", len(animals))

first = ask_animal(animals, "Первое животное: ")
second = ask_animal(animals, "Второе животное: ")

lineage_a = get_lineage(find_taxon(animals[first])["ott_id"])
lineage_b = get_lineage(find_taxon(animals[second])["ott_id"])
clade = common_clade(lineage_a, lineage_b)

print()
print(first, "-", animals[first])
print(second, "-", animals[second])
print("Ближайшая названная клада, в которую входят оба:", node_name(clade))
