// app.js - программа нашей страницы. Её выполняет браузер.

const nodes = window.TREE.nodes;          // список узлов из файла data.js

// ---------- Сколько видов и клад (шаг 23)

let leafCount = 0;
let cladeCount = 0;
for (const node of nodes) {
  if (node.kind === "leaf") {
    leafCount = leafCount + 1;
  } else {
    cladeCount = cladeCount + 1;
  }
}

const text = "В дереве " + leafCount + " видов и " + cladeCount + " клад.";
console.log(text);
document.getElementById("counts").textContent = text;

// ---------- Сервис «Общий предок» (шаг 24)

const selectA = document.getElementById("animal-a");
const selectB = document.getElementById("animal-b");
const button = document.getElementById("show");
const result = document.getElementById("result");

// Добавляет в выпадающий список одну строку - животное.
function addOption(select, node) {
  const option = document.createElement("option");
  option.value = node.id;                 // что получит программа
  option.textContent = node.ru;           // что увидит человек
  select.appendChild(option);
}

// Заполняем оба списка нашими животными.
for (const node of nodes) {
  if (node.kind === "leaf") {
    addOption(selectA, node);
    addOption(selectB, node);
  }
}
selectB.selectedIndex = 1;                // во втором списке сразу выбрано второе животное

// Добавляет в элемент box новый абзац с текстом.
function addLine(box, text) {
  const line = document.createElement("p");
  line.textContent = text;
  box.appendChild(line);
}

// Подпись клады: русское название и латинское в скобках.
function cladeTitle(clade) {
  if (clade.ru !== "") {
    return clade.ru + " [" + clade.lat + "]";
  }
  return clade.lat;
}

// Обработчик: вызывается, когда нажали кнопку.
function showAncestor() {
  const a = Number(selectA.value);
  const b = Number(selectB.value);

  result.textContent = "";                // стираем прошлый ответ

  if (a === b) {
    addLine(result, "Это одно и то же животное. Выбери двух разных.");
    return;
  }

  const ancestor = commonAncestor(nodes, a, b);
  const clade = namedClade(nodes, ancestor);

  addLine(result, nodes[a].ru + " и " + nodes[b].ru);
  if (nodes[ancestor].lat === "") {
    addLine(result, "Их последний общий предок - ветвь без названия. Ближайшая клада с названием, в которую входят оба:");
  } else {
    addLine(result, "Самая маленькая клада, в которую входят оба:");
  }
  addLine(result, cladeTitle(clade));
  if (clade.desc !== "") {
    addLine(result, clade.desc);
  }
}

// Просим браузер: когда по кнопке щёлкнут, вызови showAncestor.
button.addEventListener("click", showAncestor);
