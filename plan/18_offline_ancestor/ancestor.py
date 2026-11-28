"""Сервис «Общий предок», версия для терминала. Работает без интернета."""
from family import common_ancestor, find_leaf, load_tree, named_clade

nodes = load_tree("tree.json")


def ask_animal(prompt):
    """Спрашивает название, пока не получит животное из нашего дерева."""
    while True:
        text = input(prompt).strip()
        if text != "":
            index = find_leaf(nodes, text)
            if index is not None:
                return index
        print("  Такого животного в дереве нет.")


a = ask_animal("Первое животное: ")
b = ask_animal("Второе животное: ")
while b == a:
    print("  Это то же самое животное. Выбери другое.")
    b = ask_animal("Второе животное: ")

ancestor = common_ancestor(nodes, a, b)
clade = named_clade(nodes, ancestor)

print()
print(nodes[a]["ru"], "и", nodes[b]["ru"])
if nodes[ancestor]["lat"] == "":
    print("Их последний общий предок - ветвь без названия.")
    print("Ближайшая клада с названием, в которую входят оба:")
else:
    print("Самая маленькая клада, в которую входят оба:")

if clade["ru"] != "":
    print(" ", clade["ru"], "[" + clade["lat"] + "]")
else:
    print(" ", clade["lat"])
if clade["desc"] != "":
    print(" ", clade["desc"])
