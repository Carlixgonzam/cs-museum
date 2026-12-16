import { escapeHtml, fetchJson } from "./common.js";

const wall = document.getElementById("wall");
const form = document.getElementById("upload-form");
const options = document.getElementById("course-options");
const picker = document.getElementById("picker");
const sheets = document.getElementById("sheets");
const submit = form.querySelector('button[type="submit"]');
const message = document.getElementById("message");
const LIMIT = 20;

const pages = [];

function showMessage(text, isError = false) {
  message.textContent = text;
  message.classList.toggle("error", isError);
}

function hungSheet(page, i) {
  const earlier = i > 0
    ? `<button type="button" data-action="earlier" data-index="${i}" aria-label="Mover la hoja ${i + 1} antes">Mover antes</button>`
    : "";
  return `<li class="sheet">
    <div class="frame"><img src="${page.url}" alt="Hoja ${i + 1}: ${escapeHtml(page.file.name)}"></div>
    <div class="sheet-foot">
      <span>Hoja ${i + 1}</span>
      ${earlier}
      <button type="button" data-action="remove" data-index="${i}" aria-label="Quitar la hoja ${i + 1}">Quitar</button>
    </div>
  </li>`;
}

function emptyFrame() {
  if (pages.length >= LIMIT) return "";
  const text = pages.length
    ? `<span class="invite">Otra hoja</span>`
    : `<span class="invite">Cuelga aquí tu tarea</span>
      <span class="with-mouse">Escoge las fotos o arrástralas hasta el marco</span>
      <span class="with-touch">Toma las fotos o escógelas de la galería</span>`;
  return `<li class="sheet"><button class="frame empty-frame" type="button" data-action="add">${text}</button></li>`;
}

function drawPages() {
  sheets.innerHTML = pages.map(hungSheet).join("") + emptyFrame();
  sheets.classList.toggle("bare", pages.length === 0);
  const count = pages.length === 1 ? "1 hoja" : `${pages.length} hojas`;
  document.getElementById("medium").textContent = pages.length ? `Manuscrito, ${count}` : "Manuscrito";
}

function addFiles(files) {
  const photos = [...files].filter((file) => file.type.startsWith("image/") || /\.hei[cf]$/i.test(file.name));
  const room = LIMIT - pages.length;
  photos.slice(0, room).forEach((file) => pages.push({ file, url: URL.createObjectURL(file) }));
  if (photos.length > room) showMessage(`Caben ${LIMIT} hojas por tarea. Las demás quedaron por fuera.`, true);
  else if (photos.length < files.length) showMessage("Solo se pueden colgar fotos.", true);
  else showMessage("");
  drawPages();
}

sheets.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-action]");
  if (!button) return;
  const i = Number(button.dataset.index);
  if (button.dataset.action === "add") {
    picker.click();
    return;
  }
  if (button.dataset.action === "remove") {
    URL.revokeObjectURL(pages[i].url);
    pages.splice(i, 1);
  } else {
    [pages[i - 1], pages[i]] = [pages[i], pages[i - 1]];
  }
  showMessage("");
  drawPages();
  sheets.querySelector(`.sheet:nth-child(${Math.max(i, 1)}) button`)?.focus();
});

sheets.addEventListener("error", (event) => {
  const name = document.createElement("span");
  name.className = "no-preview";
  name.textContent = event.target.alt;
  event.target.replaceWith(name);
}, true);

picker.addEventListener("change", () => {
  addFiles(picker.files);
  picker.value = "";
});

wall.addEventListener("dragover", (event) => {
  event.preventDefault();
  wall.classList.add("receiving");
});

wall.addEventListener("dragleave", (event) => {
  if (!wall.contains(event.relatedTarget)) wall.classList.remove("receiving");
});

wall.addEventListener("drop", (event) => {
  event.preventDefault();
  wall.classList.remove("receiving");
  addFiles(event.dataTransfer.files);
});

options.addEventListener("change", (event) => {
  wall.classList.add("repainted");
  wall.dataset.wing = event.target.value;
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!pages.length) {
    showMessage("Falta colgar al menos una hoja.", true);
    sheets.querySelector(".empty-frame").focus();
    return;
  }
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

document.getElementById("today").textContent = new Date().toLocaleDateString("es-CO", { day: "numeric", month: "long", year: "numeric" });
drawPages();

const asked = new URLSearchParams(location.search).get("course") ?? localStorage.getItem("lastCourse");
const courses = await fetchJson("/api/courses");
const keys = Object.keys(courses);
const selected = keys.includes(asked) ? asked : keys[0];
wall.dataset.wing = selected;
options.insertAdjacentHTML("beforeend", keys
  .map(
    (key) => `<label data-wing="${key}">
      <input type="radio" name="course" value="${key}" ${key === selected ? "checked" : ""}>
      <span>${escapeHtml(courses[key].name)} <small>${courses[key].code}</small></span>
    </label>`,
  )
  .join(""));
