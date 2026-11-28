"""Кто доказал, что дельфины и бегемоты - родственники?"""
from otol import find_taxon, get_lineage, get_study, node_name, study_ids

lineage = get_lineage(find_taxon("Tursiops truncatus")["ott_id"])

for node in lineage:
    if node_name(node) == "Whippomorpha":
        clade = node

print("Клада:", node_name(clade))
print("Что записано в поле supported_by:")
for key in clade["supported_by"]:
    print("  ", key)
print()

ids = study_ids(clade)
print("Номера исследований:", ids)
print()

for study_id in sorted(ids):
    study = get_study(study_id)
    if study is None:
        print(study_id, "- в базе нет года публикации")
        continue
    print(study_id)
    print("  год:", study["year"])
    print("  статья:", study["ref"])
    print("  ссылка:", study["url"])
