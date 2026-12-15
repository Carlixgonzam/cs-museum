import { escapeHtml, fetchJson } from "./common.js";

const form = document.getElementById("upload-form");
const options = document.getElementById("course-options");
const picker = document.getElementById("picker");
const pageList = document.getElementById("page-list");
const submit = form.querySelector('button[type="submit"]');
const message = document.getElementById("message");

const pages = [];

function showMessage(text, isError = false) {
  message.textContent = text;
  message.classList.toggle("error", isError);
}

function drawPages() {
  pageList.innerHTML = pages
    .map(
      (page, i) => `<li>
        <figure class="page-thumb">
          <img src="${page.url}" alt="Página ${i + 1}">
          <figcaption>
            <span>p. ${i + 1}</span>
            <span>
              ${i > 0 ? `<button type="button" data-action="up" data-index="${i}">subir</button>` : ""}
              <button type="button" data-action="remove" data-index="${i}">quitar</button>
            </span>
          </figcaption>
        </figure>
      </li>`,
    )
    .join("");
  submit.disabled = pages.length === 0;
}

pageList.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-action]");
  if (!button) return;
  const i = Number(button.dataset.index);
  if (button.dataset.action === "remove") {
    URL.revokeObjectURL(pages[i].url);
    pages.splice(i, 1);
  } else {
    [pages[i - 1], pages[i]] = [pages[i], pages[i - 1]];
  }
  drawPages();
});

picker.addEventListener("change", () => {
  for (const file of picker.files) {
    pages.push({ file, url: URL.createObjectURL(file) });
  }
  picker.value = "";
  drawPages();
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData();
  data.append("course", form.elements.course.value);
  data.append("title", form.elements.title.value);
  for (const page of pages) data.append("pages", page.file);
  localStorage.setItem("lastCourse", form.elements.course.value);

  submit.disabled = true;
  const request = new XMLHttpRequest();
  request.open("POST", "/api/entries");
  request.responseType = "json";
  request.upload.addEventListener("progress", (e) => {
    if (e.lengthComputable) showMessage(`Subiendo… ${Math.round((e.loaded / e.total) * 100)} %`);
  });
  request.addEventListener("load", () => {
    if (request.status === 201) {
      location.href = `/entry/${request.response.id}`;
    } else {
      showMessage(request.response?.detail ?? `Error ${request.status}`, true);
      submit.disabled = false;
    }
  });
  request.addEventListener("error", () => {
    showMessage("Se perdió la conexión con el computador.", true);
    submit.disabled = false;
  });
  request.send(data);
});

const courses = await fetchJson("/api/courses");
const lastCourse = localStorage.getItem("lastCourse");
const keys = Object.keys(courses);
const selected = keys.includes(lastCourse) ? lastCourse : keys[0];
options.innerHTML = keys
  .map(
    (key) => `<label class="course-option">
      <input type="radio" name="course" value="${key}" ${key === selected ? "checked" : ""}>
      <span class="number">${courses[key].code}</span>
      ${escapeHtml(courses[key].name)}
    </label>`,
  )
  .join("");
