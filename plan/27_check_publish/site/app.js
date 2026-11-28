// app.js - программа нашей страницы. Её выполняет браузер.

const nodes = window.TREE.nodes;          // список узлов из файла data.js
const studies = window.TREE.studies;      // словарь исследований: номер -> сведения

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

// ---------- Фильтр по годам (шаг 25)

const yearInput = document.getElementById("year-from");
const yearCount = document.getElementById("year-count");
const yearList = document.getElementById("year-list");

// Подпись клады для списка. У ветви без названия говорим, внутри какой клады она лежит.
function cladeLabel(node) {
  if (node.lat !== "") {
    return cladeTitle(node);
  }
  return "ветвь без названия внутри клады " + cladeTitle(namedClade(nodes, node.id));
}

// Заново строит список клад, подтверждённых начиная с выбранного года.
function showRecent() {
  const yearFrom = Number(yearInput.value);

  yearList.textContent = "";              // стираем прошлый список
  let count = 0;

  for (const node of nodes) {
    if (node.kind !== "clade" || node.year === null || node.year < yearFrom) {
      continue;                           // эта клада не подходит - идём к следующей
    }
    count = count + 1;

    const item = document.createElement("li");
    item.textContent = cladeLabel(node) + " - " + node.year + " год";

    const works = document.createElement("ul");
    for (const studyId of node.studies) {
      const study = studies[studyId];
      if (study.year >= yearFrom) {
        const link = document.createElement("a");
        link.href = study.url;
        link.textContent = study.ref;
        const work = document.createElement("li");
        work.appendChild(link);
        works.appendChild(work);
      }
    }
    item.appendChild(works);
    yearList.appendChild(item);
  }

  yearCount.textContent = "Найдено клад: " + count + " из " + cladeCount + ".";
}

// Когда в поле меняют число - строим список заново.
yearInput.addEventListener("input", showRecent);

showRecent();                             // и один раз сразу, при открытии страницы
