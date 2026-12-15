import { escapeHtml, fetchJson, pad, workCard } from "./common.js";
import { renderLatex } from "./render.js";

const main = document.getElementById("room");
const [, , key, topicId] = location.pathname.split("/");
const RELEASE = "https://github.com/Carlixgonzam/manim-clases/releases/latest";
const LESSONS = {
  1: "Divisibilidad, Euclides y el teorema fundamental",
  2: "Bézout e inversos modulares",
  3: "Congruencias, residuo chino, Fermat y Wilson",
  4: "La φ de Euler y RSA",
};

function row(label, value) {
  return `<div class="field-row"><dt>${label}</dt><dd>${value}</dd></div>`;
}

function books(topic, course) {
  return topic.refs
    .map((ref) => {
      const sections = ref.sections ? `, secciones ${escapeHtml(ref.sections)}` : "";
      return `<span class="book">${escapeHtml(course.books[ref.book] ?? ref.book)}${sections}</span>`;
    })
    .join("");
}

function neighbor(topic, number, side) {
  if (!topic) return "";
  const label = side === "prev" ? `← Sala ${number}` : `Sala ${number} →`;
  return `<a class="${side}" href="/room/${key}/${topic.id}">
    <span class="section-label">${label}</span>
    <span class="title">${escapeHtml(topic.title)}</span>
  </a>`;
}

let sceneModel = "";
let polling = null;
const draftApi = `/api/rooms/${key}/${topicId}/draft`;

function draftScreen(status) {
  const screen = document.getElementById("screen");
  screen.innerHTML = status.status === "ready"
    ? `<video src="/drafts/${topicId}/preview.mp4?v=${encodeURIComponent(status.started)}" poster="/drafts/${topicId}/preview.jpg?v=${encodeURIComponent(status.started)}" autoplay muted loop playsinline controls></video>`
    : `<div class="unfinished">${status.status === "building" ? "Montando la sala…" : "Sala en montaje"}</div>`;
}

function lastProblem(status) {
  if (!status.problem) return "";
  return `<details><summary>Lo que falló en el intento anterior</summary><pre>${escapeHtml(status.problem)}</pre></details>`;
}

function drawWorkshop(status) {
  const workshop = document.getElementById("workshop");
  const states = {
    none: `<div>
        <p class="workshop-title">Esta sala está en montaje</p>
        <p>${escapeHtml(sceneModel)} puede escribir la pieza. La revisa manimgx y tú decides si se cuelga. Tarda unos minutos.</p>
      </div>
      <div class="workshop-actions"><button class="button primary-action" type="button" data-action="build">Montar sala</button></div>`,
    building: `<div>
        <p class="workshop-title"><span class="status status-transcribing">Montando la sala</span></p>
        <p>Intento ${status.attempt} de ${status.attempts} · ${escapeHtml(status.step || "")}… · ${escapeHtml(status.model || "")}</p>
        ${lastProblem(status)}
      </div>`,
    ready: `<div>
        <p class="workshop-title">Borrador listo</p>
        <p>${escapeHtml(status.idea || "")}</p>
        <p class="workshop-note">Lo escribió ${escapeHtml(status.model || "")} en ${status.attempt} ${status.attempt === 1 ? "intento" : "intentos"}. Míralo arriba antes de colgarlo.</p>
      </div>
      <div class="workshop-actions">
        <button class="button primary-action" type="button" data-action="publish">Colgar en la sala</button>
        <button class="button" type="button" data-action="build">Intentar otra vez</button>
        <button class="button quiet" type="button" data-action="discard">Descartar</button>
      </div>`,
    error: `<div>
        <p class="workshop-title status-error">No se pudo montar</p>
        <pre>${escapeHtml(status.error || "")}</pre>
      </div>
      <div class="workshop-actions">
        <button class="button primary-action" type="button" data-action="build">Intentar otra vez</button>
        <button class="button quiet" type="button" data-action="discard">Descartar</button>
      </div>`,
  };
  workshop.innerHTML = states[status.status] ?? states.none;
  draftScreen(status);
}

async function refreshDraft() {
  const status = await fetchJson(draftApi);
  drawWorkshop(status);
  clearTimeout(polling);
  if (status.status === "building") polling = setTimeout(refreshDraft, 3000);
}

async function draftAction(action) {
  if (action === "discard" && !confirm("¿Descartar este borrador?")) return;
  if (action === "build") {
    drawWorkshop(await fetchJson(draftApi, { method: "POST" }));
    polling = setTimeout(refreshDraft, 3000);
  } else if (action === "publish") {
    await fetchJson(`${draftApi}/publish`, { method: "POST" });
    location.reload();
  } else if (action === "discard") {
    drawWorkshop(await fetchJson(draftApi, { method: "DELETE" }));
  }
}

main.addEventListener("click", (event) => {
  const button = event.target.closest("[data-action]");
  if (!button) return;
  button.disabled = true;
  draftAction(button.dataset.action).catch((error) => {
    button.disabled = false;
    alert(error.message);
  });
});

async function load() {
  const data = await fetchJson("/api/museum");
  const course = data.courses[key];
  const index = course.topics.findIndex((t) => t.id === topicId);
  const topic = course.topics[index];
  const number = index + 1;
  const exhibit = data.exhibits[topicId] ?? {};
  const piece = exhibit.piece && data.pieces.includes(exhibit.piece) ? exhibit.piece : null;
  const works = data.entries.filter((e) => e.course === key && e.topics.includes(topicId));
  const inventory = `${key}.${pad(number)}`;
  document.title = `${topic.title} · Museo de matemáticas`;

  const screen = piece
    ? `<video src="/pieces/${piece}.mp4" poster="/pieces/${piece}.jpg" autoplay muted loop playsinline controls aria-label="${escapeHtml(topic.title)}"></video>`
    : `<div class="unfinished">Sala en montaje</div>`;
  const banner = piece ? "" : `<section class="workshop" id="workshop" aria-live="polite"></section>`;
  const lesson = exhibit.lesson
    ? row("Lección completa", `<a href="${RELEASE}" target="_blank" rel="noopener">Módulo ${exhibit.lesson}: ${escapeHtml(LESSONS[exhibit.lesson])}</a>`)
    : "";
  const week = topic.week ? `, semana ${topic.week}` : "";

  main.innerHTML = `
    <section class="viewer" aria-label="Pieza"><div class="viewer-inner" id="screen">${screen}</div></section>
    ${banner}
    <div class="page">
      <div class="record">
        <div>
          <span class="kicker">Ala ${course.code} · ${escapeHtml(course.name)}</span>
          <h1>${escapeHtml(topic.title)}</h1>
          <p class="byline">${escapeHtml(exhibit.origin ?? "Sin atribución")}</p>
          ${exhibit.date ? `<p class="byline">${escapeHtml(exhibit.date)}</p>` : ""}
          <span class="number">Inv. ${inventory}</span>
        </div>
        <aside class="location">
          <p class="section-label">${piece ? "Expuesta en el museo" : "En montaje"}</p>
          <strong>Sala ${number}</strong>
          <p>Ala ${course.code}${week}</p>
          <a class="arrow-link" href="/plan#ala-${key}">Ver en el plano</a>
        </aside>
      </div>
      <dl class="fields">
        ${row("Descripción", renderLatex(exhibit.text ?? ""))}
        ${row("Técnica", piece ? `Animación hecha con Manim<span id="duration"></span>` : "Pieza en preparación")}
        ${row("Bibliografía", books(topic, course))}
        ${lesson}
        ${row("Número de inventario", `<span class="number">${inventory}</span>`)}
      </dl>
      <section>
        <div class="band-head"><h2>Tareas en esta sala</h2></div>
        ${works.length
          ? `<ul class="works-grid">${works.map((work) => workCard(work)).join("")}</ul>`
          : `<p class="empty">Todavía no hay tareas colgadas aquí. Se cuelgan solas cuando una transcripción queda con este tema.</p>`}
      </section>
      <nav class="neighbors" aria-label="Salas vecinas">
        ${neighbor(course.topics[index - 1], number - 1, "prev")}
        ${neighbor(course.topics[index + 1], number + 1, "next")}
      </nav>
    </div>`;

  if (!piece) {
    sceneModel = data.scene_model;
    refreshDraft();
  }
  const video = main.querySelector("video");
  if (video) {
    const show = () => {
      document.getElementById("duration").textContent = `, ${Math.round(video.duration)} s`;
    };
    if (video.readyState >= 1) show();
    else video.addEventListener("loadedmetadata", show, { once: true });
  }
}

load().catch((error) => {
  main.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
