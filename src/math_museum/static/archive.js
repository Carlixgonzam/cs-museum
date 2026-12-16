import { escapeHtml, fetchJson, keptWork, openDoors } from "./common.js";

const shelves = document.getElementById("shelves");

let courses = {};
let entries = [];
let doors = null;

const worksOf = (key) => entries.filter((entry) => entry.course === key);

function count(key) {
  const total = worksOf(key).length;
  if (!total) return "sin tareas";
  return total === 1 ? "1 tarea" : `${total} tareas`;
}

function wing(key) {
  const own = worksOf(key);
  return `<section class="wall stores" data-wing="${key}">
    <div class="wall-title"><h1>Archivo</h1></div>
    <header class="wall-head">
      <h2>${escapeHtml(courses[key].name)}</h2>
      <a href="/upload?course=${key}">${own.length ? "Subir otra tarea" : "Subir la primera tarea"}</a>
    </header>
    <ul class="shelf ${own.length ? "" : "vacant"}" aria-label="${escapeHtml(courses[key].name)}, ${count(key)}">${own.map(keptWork).join("")}</ul>
  </section>`;
}

async function load() {
  [courses, entries] = await Promise.all([fetchJson("/api/courses"), fetchJson("/api/entries")]);
  entries.sort((a, b) => b.created.localeCompare(a.created));
  if (doors) doors.refresh();
  else doors = openDoors(courses, entries[0]?.course, (key) => (shelves.innerHTML = wing(key)), count);
  if (entries.some((entry) => entry.status === "pending" || entry.status === "transcribing")) {
    setTimeout(load, 4000);
  }
}

load().catch((error) => {
  shelves.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
