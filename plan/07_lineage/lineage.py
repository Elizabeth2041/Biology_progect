from otol import find_taxon, get_lineage, node_name

taxon = find_taxon("Tursiops truncatus")
lineage = get_lineage(taxon["ott_id"])

print("Узлов в родословной:", len(lineage))
print()

named = 0
for node in lineage:
    name = node_name(node)
    if name == "":
        print("   |   (узел без названия", node["node_id"] + ")")
    else:
        print(name)
        named = named + 1

print()
print("Из них с названием:", named)
