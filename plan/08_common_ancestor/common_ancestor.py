from otol import find_taxon, get_lineage, node_name


def steps_to_common(lineage_a, lineage_b):
    """Сколько шагов вверх от A до первого узла, который есть и в родословной B."""
    ids_b = set()                        # множество: номера всех узлов родословной B
    for node in lineage_b:
        ids_b.add(node["node_id"])

    for i in range(len(lineage_a)):      # поднимаемся по родословной A
        if lineage_a[i]["node_id"] in ids_b:
            return i


def show_common(name_a, name_b):
    lineage_a = get_lineage(find_taxon(name_a)["ott_id"])
    lineage_b = get_lineage(find_taxon(name_b)["ott_id"])

    steps = steps_to_common(lineage_a, lineage_b)
    ancestor = lineage_a[steps]          # сам узел - общий предок

    print(name_a, "и", name_b)
    print("  шагов вверх от первого вида:", steps)
    print("  номер узла:", ancestor["node_id"])
    print("  название узла:", node_name(ancestor) or "(без названия)")
    print()


show_common("Tursiops truncatus", "Hippopotamus amphibius")
show_common("Tursiops truncatus", "Carcharodon carcharias")
show_common("Felis catus", "Canis lupus")
