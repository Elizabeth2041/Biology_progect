from kinship import common_clade, steps_to_common
from otol import ask, find_taxon, get_lineage, node_name

name_a = "Tursiops truncatus"        # афалина (дельфин)
name_b = "Hippopotamus amphibius"    # бегемот
name_c = "Carcharodon carcharias"    # белая акула

taxon_a = find_taxon(name_a)
taxon_b = find_taxon(name_b)
taxon_c = find_taxon(name_c)

lineage_a = get_lineage(taxon_a["ott_id"])
lineage_b = get_lineage(taxon_b["ott_id"])
lineage_c = get_lineage(taxon_c["ott_id"])

steps_ab = steps_to_common(lineage_a, lineage_b)
steps_ac = steps_to_common(lineage_a, lineage_c)

print(name_a, "и", name_b)
print("  общая клада:", node_name(common_clade(lineage_a, lineage_b)))
print("  до общего предка шагов вверх:", steps_ab)
print(name_a, "и", name_c)
print("  общая клада:", node_name(common_clade(lineage_a, lineage_c)))
print("  до общего предка шагов вверх:", steps_ac)
print()

if steps_ab < steps_ac:
    print("Вывод:", name_a, "ближе к", name_b, "чем к", name_c)
elif steps_ab > steps_ac:
    print("Вывод:", name_a, "ближе к", name_c, "чем к", name_b)
else:
    print("Вывод:", name_b, "и", name_c, "одинаково далеки от", name_a)

# Проверка: у сервера есть готовый метод, который сам ищет общего предка.
# Сравним его ответ с нашим.
answer = ask("tree_of_life/mrca", {"ott_ids": [taxon_a["ott_id"], taxon_b["ott_id"]]})
print()
print("Наш общий предок:    ", lineage_a[steps_ab]["node_id"])
print("Общий предок сервера:", answer["mrca"]["node_id"])
