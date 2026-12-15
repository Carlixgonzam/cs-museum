import { escapeHtml, fetchJson, workCard } from "./common.js";

const ledger = document.getElementById("ledger");
const filters = document.getElementById("filters");
let courses = {};
let entries = [];
let chosen = "all";

function draw() {
  const shown = entries.filter((entry) => chosen === "all" || entry.course === chosen);
  const options = [["all", "Todas"], ...Object.entries(courses).map(([key, course]) => [key, course.name])];
  filters.innerHTML = `${options
    .map(([key, name]) => `<button class="chip" type="button" data-course="${key}" aria-pressed="${key === chosen}">${escapeHtml(name)}</button>`)
    .join("")}<span class="count">${shown.length === 1 ? "1 tarea" : `${shown.length} tareas`}</span>`;
  ledger.innerHTML = shown.length
    ? `<ul class="works-grid">${shown.map((entry) => workCard(entry, courses[entry.course]?.code)).join("")}</ul>`
    : `<p class="empty">Nada todavía. <a href="/upload">Sube la primera tarea</a>.</p>`;
}

filters.addEventListener("click", (event) => {
  const button = event.target.closest("[data-course]");
  if (!button) return;
  chosen = button.dataset.course;
  draw();
});

async function load() {
  [courses, entries] = await Promise.all([fetchJson("/api/courses"), fetchJson("/api/entries")]);
  entries.sort((a, b) => b.created.localeCompare(a.created));
  draw();
  if (entries.some((entry) => entry.status === "pending" || entry.status === "transcribing")) {
    setTimeout(load, 4000);
  }
}

load().catch((error) => {
  ledger.innerHTML = `<p class="message error">${escapeHtml(error.message)}</p>`;
});
