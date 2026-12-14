import { STATUS_LABELS, escapeHtml, fetchJson, formatDate } from "./common.js";

const ledger = document.getElementById("ledger");

function row(entry) {
  return `<li>
    <a class="row" href="/entry/${entry.id}">
      <span class="number">Nº ${entry.id}</span>
      <span class="title">${escapeHtml(entry.title || "Sin título")}</span>
      <span class="date">${formatDate(entry.created)}</span>
      <span class="status status-${entry.status}">${STATUS_LABELS[entry.status]}</span>
    </a>
  </li>`;
}

function wing(key, course, entries) {
  const rows = entries.filter((entry) => entry.course === key);
  const count = rows.length === 1 ? "1 tarea" : `${rows.length} tareas`;
  const body = rows.length
    ? `<ol class="rows">${rows.map(row).join("")}</ol>`
    : `<p class="empty">Nada todavía.</p>`;
  return `<section class="wing">
    <header class="wing-head">
      <h2>${escapeHtml(course.name)}</h2>
      <span class="code">${course.code}</span>
      <span class="count">${count}</span>
    </header>
    ${body}
  </section>`;
}

async function load() {
  const [courses, entries] = await Promise.all([fetchJson("/api/courses"), fetchJson("/api/entries")]);
  ledger.innerHTML = Object.entries(courses)
    .map(([key, course]) => wing(key, course, entries))
    .join("");
  if (entries.some((entry) => entry.status === "pending" || entry.status === "transcribing")) {
    setTimeout(load, 4000);
  }
}

load().catch((error) => {
  ledger.innerHTML = `<p class="message error">${escapeHtml(error.message)}</p>`;
});
