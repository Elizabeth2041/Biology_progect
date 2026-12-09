// quiz.js - викторина на главной странице. Её выполняет браузер.

// Вопросы. У каждого:
//   text    - сам вопрос;
//   options - два варианта ответа;
//   answer  - номер правильного варианта (счёт с нуля: 0 - первый, 1 - второй);
//   explain - пояснение, которое видно после ответа;
//   branches - какие ветви схемы подсветить (имена из data-branch в index.html).
const questions = [
  {
    text: "Кто ближе к птицам — крокодилы или ящерицы?",
    options: ["Крокодилы", "Ящерицы"],
    answer: 0,
    explain: "У крокодилов и птиц общий предок жил позже, чем общий предок птиц и ящериц.",
    branches: ["crocodile", "bird"],
  },
  {
    text: "Являются ли «рыбы» кладой?",
    options: ["Да", "Нет"],
    answer: 1,
    explain: "Ветвь, в которую попадают все рыбы, включает и амфибий, и птиц, и нас с вами.",
    branches: ["trunk", "fish", "amphibian", "mammal", "lizard", "crocodile", "bird"],
  },
  {
    text: "Грибы ближе к животным или к растениям?",
    options: ["К животным", "К растениям"],
    answer: 0,
    explain: "Грибы и животные — соседние ветви дерева жизни. Растения отделились раньше.",
    branches: [],
  },
];

// Элементы страницы, с которыми работает программа.
const countBox = document.getElementById("quiz-count");
const questionBox = document.getElementById("quiz-question");
const optionButtons = document.querySelectorAll(".quiz-option");
const resultBox = document.getElementById("quiz-result");
const messageBox = document.getElementById("quiz-message");
const nextButton = document.getElementById("quiz-next");
const branches = document.querySelectorAll(".branch");

let current = 0;        // номер вопроса, который сейчас на экране

// Подсвечивает на схеме ветви из списка names, с остальных подсветку снимает.
function highlight(names) {
  for (const branch of branches) {
    if (names.includes(branch.dataset.branch)) {
      branch.classList.add("is-active");
    } else {
      branch.classList.remove("is-active");
    }
  }
}

// Показывает вопрос с номером current.
function showQuestion() {
  const question = questions[current];

  countBox.textContent = "Вопрос " + (current + 1) + " / " + questions.length;
  questionBox.textContent = question.text;

  for (let i = 0; i < optionButtons.length; i = i + 1) {
    optionButtons[i].textContent = question.options[i];
    optionButtons[i].className = "quiz-option";   // убираем цвета прошлого ответа
    optionButtons[i].disabled = false;
  }

  resultBox.hidden = true;
  highlight([]);
}

// Проверяет ответ: picked - номер кнопки, на которую нажали.
function checkAnswer(picked) {
  const question = questions[current];

  for (let i = 0; i < optionButtons.length; i = i + 1) {
    optionButtons[i].disabled = true;
    if (i === question.answer) {
      optionButtons[i].classList.add("is-correct");
    } else if (i === picked) {
      optionButtons[i].classList.add("is-wrong");
    } else {
      optionButtons[i].classList.add("is-other");
    }
  }

  if (picked === question.answer) {
    messageBox.textContent = "Верно! 🌱 " + question.explain;
  } else {
    messageBox.textContent = "Не совсем — эволюция любит удивлять. " + question.explain;
  }

  resultBox.hidden = false;
  highlight(question.branches);
}

// Переходит к следующему вопросу. После последнего - снова к первому.
function nextQuestion() {
  current = current + 1;
  if (current === questions.length) {
    current = 0;
  }
  showQuestion();
}

// Связываем кнопки с функциями: что делать при нажатии.
for (let i = 0; i < optionButtons.length; i = i + 1) {
  optionButtons[i].addEventListener("click", function () {
    checkAnswer(i);
  });
}
nextButton.addEventListener("click", nextQuestion);
