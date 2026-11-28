"""Делает из tree.json файл data.js, который умеет читать страница.

Запуск:  python3 make_data.py
"""
import json
from pathlib import Path

HERE = Path(__file__).parent                         # папка, где лежит эта программа
DATA = HERE.parent / "20_images" / "tree.json"       # дерево из шага 20

with open(DATA, encoding="utf-8") as file:
    data = json.load(file)

text = json.dumps(data, ensure_ascii=False, indent=1)

with open(HERE / "data.js", "w", encoding="utf-8") as file:
    file.write("// Этот файл создан программой make_data.py. Руками его не правят.\n")
    file.write("window.TREE = " + text + ";\n")

print("Данные записаны в data.js")
print("Узлов:", len(data["nodes"]), "- исследований:", len(data["studies"]))
