"""Памятка: типы объектов Python, которые встречаются в проекте.

Запусти файл и сравни вывод с тем, что ожидаешь:  python3 examples.py
"""
from collections import defaultdict
from pathlib import Path

print("--- 1. Строка (str)")
name = "Tursiops truncatus"
print(name.lower())                  # tursiops truncatus
print(name.split(" "))               # ['Tursiops', 'truncatus']
print(name.startswith("Tursiops"))   # True
print("  афалина \n".strip())        # афалина
print("ott" + str(124230))           # ott124230
print(f"У вида {name} номер {124230}")

print("--- 2. Числа (int, float) и логические значения (bool)")
tips = 2385875
seconds = 29.7
is_synonym = False
print(tips + 1, seconds * 2, not is_synonym)

print("--- 3. None - «ничего нет»")
parent_of_root = None
print(parent_of_root is None)        # True

print("--- 4. Список (list)")
lineage = ["Tursiops truncatus", "Tursiops", "Delphinidae", "Cetacea"]
print(lineage[0], lineage[-1])       # первый и последний
print(len(lineage))                  # 4
print(lineage[1:3])                  # срез: ['Tursiops', 'Delphinidae']
lineage.append("Whippomorpha")
print("Cetacea" in lineage)          # True
for i in range(len(lineage)):
    print(i, lineage[i])

print("--- 5. Словарь (dict)")
taxon = {"name": "Tursiops truncatus", "rank": "species", "ott_id": 124230}
print(taxon["name"])                 # значение по ключу
print("rank" in taxon)               # есть ли такой ключ: True
print(taxon.get("flags", []))        # ключа нет - вернётся запасное значение []
taxon["ru"] = "Афалина"              # новый ключ
for key in taxon:
    print(key, "->", taxon[key])

print("--- 6. Вложенные структуры: словарь в словаре, список словарей")
answer = {"root": {"num_tips": 2385875, "taxon": {"name": "cellular organisms"}}}
print(answer["root"]["taxon"]["name"])
matches = [{"taxon": {"ott_id": 563166}}, {"taxon": {"ott_id": 563163}}]
print(matches[0]["taxon"]["ott_id"])

print("--- 7. Кортеж (tuple)")
pair = ("Felis catus", "Домашняя кошка")
latin, russian = pair                # распаковка: два значения - в две переменные
print(latin, "|", russian)
table = [(28, "Волк"), (10, "Шимпанзе"), (28, "Кошка")]
table.sort()                         # сначала по первому элементу, потом по второму
print(table)

print("--- 8. Множество (set)")
ids = {"ott1", "ott2"}
ids.add("ott2")                      # повтор не добавится
ids.add("ott3")
print(len(ids), "ott3" in ids)       # 3 True
print({"a", "b"} | {"b", "c"})       # объединение
print({"a", "b"} - {"b", "c"})       # разность: {'a'}

print("--- 9. Байты (bytes)")
data = "привет".encode("utf-8")      # текст -> байты
print(data, len(data))               # 12 байтов на 6 букв
print(data.decode("utf-8"))          # байты -> текст

print("--- 10. Путь (Path)")
folder = Path("cache")
path = folder / "answer.json"        # знак / склеивает части пути
print(path, path.name, path.exists())

print("--- 11. Функция - тоже объект")


def node_name(node):
    """Название узла или пустая строка."""
    if "taxon" in node:
        return node["taxon"]["name"]
    return ""


print(node_name({"taxon": {"name": "Cetacea"}}), repr(node_name({})))

print("--- 12. Мелочи, которые встретятся в уроках")
print(", ".join(["кошка", "лев", "волк"]))                # склеить список строк в одну строку
print(repr(" кошка "))                                    # строка в кавычках: видны пробелы
print(list(range(2, 5)))                                  # [2, 3, 4] - с 2 до 5, не включая 5
print(f"{29.71:.1f} секунды, {7:3} шагов")                # одна цифра после точки; число в 3 позиции
print("" or "(без названия)")                             # пустая строка заменяется запасной
with open("animals_example.txt", "w", encoding="utf-8") as file:
    file.write("Felis catus\tДомашняя кошка\n")           # \t - табуляция, \n - конец строки
with open("animals_example.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip().split("\t"))
Path("animals_example.txt").unlink()                      # удалить файл

print("--- 13. Встретятся в коде настоящего проекта")
names = [taxon["name"].upper() for taxon in [taxon]]      # генератор списка
print(names)
children = defaultdict(list)                              # словарь с готовым пустым списком
children["Cetacea"].append("Tursiops")
print(dict(children))
chain = ["вид", "род", "семейство"]
print(list(zip(chain, chain[1:])))                        # пары соседей
print(sorted(table, key=lambda row: row[1]))              # сортировка по второму элементу
