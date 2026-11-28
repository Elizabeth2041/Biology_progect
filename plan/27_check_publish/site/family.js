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

// Ищет наше животное, в русском названии которого встречается text.
function findLeaf(nodes, text) {
  for (const node of nodes) {
    if (node.kind === "leaf" && node.ru.toLowerCase().includes(text.toLowerCase())) {
      return node.id;
    }
  }
  return null;
}

// К кому ближе a: к b или к c? Возвращает номер более близкого или null.
function closer(nodes, a, b, c) {
  const path = pathToRoot(nodes, a);
  const stepsB = path.indexOf(commonAncestor(nodes, a, b));
  const stepsC = path.indexOf(commonAncestor(nodes, a, c));
  if (stepsB < stepsC) {
    return b;
  }
  if (stepsC < stepsB) {
    return c;
  }
  return null;
}
