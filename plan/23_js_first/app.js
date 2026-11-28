// app.js - программа нашей страницы. Её выполняет браузер.

const nodes = window.TREE.nodes;          // список узлов из файла data.js

// Считаем виды и клады.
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

console.log(text);                        // печать в консоль браузера

// Находим на странице элемент с id="counts" и меняем его текст.
document.getElementById("counts").textContent = text;
