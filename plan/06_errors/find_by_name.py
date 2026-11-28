from otol import find_taxon

while True:
    name = input("Латинское название (пустая строка - выход): ").strip()
    if name == "":
        break

    taxon = find_taxon(name)
    if taxon is None:
        print("  В базе нет названия", repr(name), "- проверь, нет ли опечатки.")
        continue

    print("  Название в базе:", taxon["name"])
    if taxon["name"].lower() != name.lower():
        print("  Ты ввёл устаревшее название (синоним). Сейчас принято:", taxon["name"])
    print("  Ранг:", taxon["rank"])
    print("  Номер (ott_id):", taxon["ott_id"])
