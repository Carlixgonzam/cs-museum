import { escapeHtml } from "./render.js";

export { escapeHtml };

export const STATUS_LABELS = {
  pending: "En cola",
  transcribing: "Transcribiendo",
  ready: "Lista",
  error: "Error",
};

export async function fetchJson(url, options) {
  const response = await fetch(url, options);
  if (!response.ok) {
    let detail = `Error ${response.status}`;
    try {
      detail = (await response.json()).detail ?? detail;
    } catch {}
    throw new Error(detail);
  }
  return response.json();
}

export function formatDate(iso) {
  return new Date(iso).toLocaleDateString("es-CO", { day: "numeric", month: "short", year: "numeric" });
}

export function refsText(topic, course) {
  return topic.refs.map((ref) => (ref.sections ? `${ref.book} ${ref.sections}` : course.books[ref.book])).join(" · ");
}

export function pad(n) {
  return String(n).padStart(2, "0");
}

export function workCard(work, label = "") {
  const image = work.pages > 0
    ? `<img src="/api/entries/${work.id}/pages/01.jpg" alt="" loading="lazy">`
    : `<span class="no-image">Sin páginas</span>`;
  const status = work.status ? `<span class="status status-${work.status}">${STATUS_LABELS[work.status]}</span>` : "";
  const date = work.created ? `<span>${formatDate(work.created)}</span>` : "";
  const extra = label ? `<span>${escapeHtml(label)}</span>` : "";
  return `<li class="work"><a href="/entry/${work.id}">
    <span class="thumb">${image}</span>
    <span class="number">Nº ${work.id}</span>
    <span class="title">${escapeHtml(work.title || "Sin título")}</span>
    <span class="meta">${extra}${date}${status}</span>
  </a></li>`;
}

export function museumRooms(data) {
  return Object.entries(data.courses).flatMap(([key, course]) =>
    course.topics.map((topic, index) => {
      const exhibit = data.exhibits[topic.id] ?? {};
      const piece = exhibit.piece && data.pieces.includes(exhibit.piece) ? exhibit.piece : null;
      return { key, course, topic, index, number: index + 1, exhibit, piece };
    }),
  );
}
