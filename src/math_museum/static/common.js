import { escapeHtml, renderLatex } from "./render.js";

export { escapeHtml };

const STATES = { pending: "En cola", transcribing: "Transcribiendo", error: "No se pudo transcribir" };

export const STATUS_LABELS = {
  pending: "En cola",
  transcribing: "Transcribiendo",
  ready: "Lista",
  error: "Error",
};

export async function fetchJson(url, options) {
  const response = await fetch(url, options).catch(() => {
    throw new Error("El museo no responde. Revisa que esté encendido en la terminal y recarga la página.");
  });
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
  return topic.refs.map((ref) => (ref.sections ? `${ref.book} ${ref.sections}` : course.books[ref.book])).join("; ");
}

export function pad(n) {
  return String(n).padStart(2, "0");
}

export function workCard(work, label = "") {
  const image = work.pages > 0
    ? `<img src="/api/entries/${work.id}/pages/01.jpg" alt="" loading="lazy">`
    : `<span class="no-image">Sin páginas</span>`;
  const status = work.status && work.status !== "ready" ? `<span class="status status-${work.status}">${STATUS_LABELS[work.status]}</span>` : "";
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

export function roomLink(room) {
  return `/room/${room.key}/${room.topic.id}`;
}

export function cartel(room, extra = "") {
  const { exhibit, piece } = room;
  const maker = exhibit.origin ? `<p class="maker">${escapeHtml(exhibit.origin)}</p>` : "";
  const date = exhibit.date ? `<p>${escapeHtml(exhibit.date)}</p>` : "";
  const medium = piece ? `<p>Animación en Manim<span class="duration"></span></p>` : "<p>Pieza en preparación</p>";
  return `<div class="cartel">
    ${maker}${date}${medium}
    <div class="cartel-text">${renderLatex(exhibit.text ?? "")}</div>
    <p class="inventory">Inv. ${room.key}.${pad(room.number)}</p>
    ${extra}
  </div>`;
}

export function showDuration(video) {
  const write = () => {
    document.querySelector(".cartel .duration").textContent = `, ${Math.round(video.duration)} s`;
  };
  if (video.readyState >= 1) write();
  else video.addEventListener("loadedmetadata", write, { once: true });
}

export function wantsStillness() {
  return matchMedia("(prefers-reduced-motion: reduce)").matches;
}

export function keptWork(entry) {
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
