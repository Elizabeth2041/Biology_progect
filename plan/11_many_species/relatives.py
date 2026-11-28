"""Кто кому ближе: все животные списка, от самых близких родственников к самым далёким."""
import sys
import time

from kinship import steps_to_common
from otol import find_taxa, get_lineage
from tables import read_table

start = time.time()                      # засекаем время

rows = read_table("animals.tsv")

# 1. Все названия - одним запросом.
latin_names = []
for latin, russian in rows:
    latin_names.append(latin)
taxa = find_taxa(latin_names)

for latin in latin_names:
    if latin not in taxa:
        sys.exit(f"В базе нет названия {latin} - исправь его в animals.tsv")

# 2. Родословные - по одному запросу на животное.
lineages = {}                            # словарь: русское название -> родословная
for latin, russian in rows:
    lineages[russian] = get_lineage(taxa[latin]["ott_id"])
    print("Скачана родословная:", russian, "-", len(lineages[russian]), "узлов")
    time.sleep(0.2)                      # пауза, чтобы не засыпать сервер запросами

print(f"Готово за {time.time() - start:.1f} секунды")
print()

# 3. Сортируем всех по близости к одному животному.
hero = "Человек разумный"
table = []                               # список кортежей (шаги, название)
for russian in lineages:
    if russian != hero:
        steps = steps_to_common(lineages[hero], lineages[russian])
        table.append((steps, russian))
table.sort()                             # кортежи сортируются по первому элементу

print("Родственники животного", hero, "- от близких к далёким:")
for steps, russian in table:
    print(f"  {steps:3} шагов вверх до общего предка - {russian}")
