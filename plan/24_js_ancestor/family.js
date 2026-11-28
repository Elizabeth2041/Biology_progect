// family.js - родство по нашему дереву.
// Это перевод файла family.py из шага 18 с Python на JavaScript.
// Здесь нет ни слова про страницу: только работа со списком узлов.

// Путь от узла до корня: список номеров узлов, начиная с самого узла.
function pathToRoot(nodes, index) {
  const path = [];
  while (index !== null) {
    path.push(index);
    index = nodes[index].parent;
  }
  return path;
}

// Номер последнего общего предка узлов a и b.
function commonAncestor(nodes, a, b) {
  const seen = new Set(pathToRoot(nodes, a));
  for (const index of pathToRoot(nodes, b)) {
    if (seen.has(index)) {
      return index;
    }
  }
}

// Ближайшая клада с названием: сам узел или кто-то выше него.
function namedClade(nodes, index) {
  while (nodes[index].lat === "") {
    index = nodes[index].parent;
  }
  return nodes[index];
}
