// check.js - проверка дерева фактами. Перевод check.py из шага 18.

const nodes = window.TREE.nodes;

// Каждая строка: [кто, к кому он ближе, чем к кому]
const facts = [
  ["дельфин", "бегемот", "акула"],        // киты - родственники бегемотов, а не рыб
  ["щука", "человек", "акула"],           // костные рыбы ближе к нам, чем к акулам
  ["воробей", "крокодил", "ящерица"],     // птицы - ближайшие родственники крокодилов
  ["пчела", "дафния", "речной рак"],      // насекомые - ветвь внутри ракообразных
  ["кошка", "лев", "волк"],
  ["человек", "шимпанзе", "кошка"],
  ["лягушка", "человек", "щука"],         // четвероногие - одна ветвь
];

const report = document.getElementById("report");
let errors = 0;

for (const fact of facts) {
  const [who, near, far] = fact;          // распаковка, как в Python: who, near, far = fact
  const a = findLeaf(nodes, who);
  const b = findLeaf(nodes, near);
  const c = findLeaf(nodes, far);

  const line = document.createElement("li");
  if (a !== null && b !== null && c !== null && closer(nodes, a, b, c) === b) {
    line.textContent = "верно: " + who + " ближе к " + near + ", чем к " + far;
  } else {
    line.textContent = "ОШИБКА: " + who + " НЕ ближе к " + near + ", чем к " + far;
    errors = errors + 1;
  }
  report.appendChild(line);
}

document.getElementById("total").textContent =
  "Проверено фактов: " + facts.length + " - ошибок: " + errors;
