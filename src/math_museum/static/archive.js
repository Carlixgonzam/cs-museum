import { escapeHtml, fetchJson, keptWork } from "./common.js";

const shelves = document.getElementById("shelves");

function wing(key, course, entries, first) {
  const own = entries.filter((entry) => entry.course === key);
  const count = own.length === 1 ? "1 tarea" : `${own.length} tareas`;
  return `<section class="wall stores" data-wing="${key}" id="ala-${key}">
    ${first ? `<div class="wall-title"><h1>Archivo</h1></div>` : ""}
    <header class="wall-head">
      <h2>${escapeHtml(course.name)}</h2>
      <a href="/upload?course=${key}">${own.length ? "Subir otra tarea" : "Subir la primera tarea"}</a>
    </header>
    <ul class="shelf ${own.length ? "" : "vacant"}" aria-label="${escapeHtml(course.name)}, ${count}">${own.map(keptWork).join("")}</ul>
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
