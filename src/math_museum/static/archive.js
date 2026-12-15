import { escapeHtml, fetchJson, formatDate } from "./common.js";

const shelves = document.getElementById("shelves");
const STATES = { pending: "En cola", transcribing: "Transcribiendo", error: "No se pudo transcribir" };

function work(entry) {
  const state = STATES[entry.status] ? `<span class="work-state">${STATES[entry.status]}</span>` : "";
  const behind = Math.min(Math.max(entry.pages - 1, 0), 3);
  const sheet = entry.pages
    ? `<img src="/api/entries/${entry.id}/pages/01.jpg" alt="" loading="lazy">`
    : `<span class="blank-sheet"></span>`;
  return `<li><a class="kept" href="/entry/${entry.id}">
    <span class="standing"><span class="stack behind-${behind}">${sheet}</span></span>
    <span class="kept-label">
      <span class="kept-title">${escapeHtml(entry.title || "Sin título")}</span>
      <span>${formatDate(entry.created)}${entry.pages > 1 ? `, ${entry.pages}\u00a0hojas` : ""}</span>
      ${state}
    </span>
  </a></li>`;
}

function wing(key, course, entries, first) {
  const own = entries.filter((entry) => entry.course === key);
  const count = own.length === 1 ? "1 tarea" : `${own.length} tareas`;
  return `<section class="wall stores" data-wing="${key}" id="ala-${key}">
    ${first ? `<div class="wall-title"><h1>Archivo</h1></div>` : ""}
    <header class="wall-head">
      <h2>${escapeHtml(course.name)}</h2>
      <a href="/upload?course=${key}">${own.length ? "Subir otra tarea" : "Subir la primera tarea"}</a>
    </header>
    <ul class="shelf ${own.length ? "" : "vacant"}" aria-label="${escapeHtml(course.name)}, ${count}">${own.map(work).join("")}</ul>
  </section>`;
}

async function load() {
  const [courses, entries] = await Promise.all([fetchJson("/api/courses"), fetchJson("/api/entries")]);
  entries.sort((a, b) => b.created.localeCompare(a.created));
  shelves.innerHTML = Object.entries(courses)
    .map(([key, course], i) => wing(key, course, entries, i === 0))
    .join("");
  if (entries.some((entry) => entry.status === "pending" || entry.status === "transcribing")) {
    setTimeout(load, 4000);
  }
}

load().catch((error) => {
  shelves.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
