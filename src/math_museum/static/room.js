import { cartel, escapeHtml, fetchJson, museumRooms, roomLink, showDuration, wantsStillness, workCard } from "./common.js";

const main = document.getElementById("room");
const [, , key, topicId] = location.pathname.split("/");
const RELEASE = "https://github.com/Carlixgonzam/manim-clases/releases/latest";
const LESSONS = {
  1: "Divisibilidad, Euclides y el teorema fundamental",
  2: "Bézout e inversos modulares",
  3: "Congruencias, residuo chino, Fermat y Wilson",
  4: "La φ de Euler y RSA",
};

function books(topic, course) {
  return topic.refs
    .map((ref) => {
      const plural = /[,–-]/.test(ref.sections) ? "secciones" : "sección";
      const sections = ref.sections ? `, ${plural} ${escapeHtml(ref.sections)}` : "";
      return `<li>${escapeHtml(course.books[ref.book] ?? ref.book)}${sections}</li>`;
    })
    .join("");
}

function doorway(room, side) {
  if (!room) return "";
  const view = room.piece ? `<img src="/pieces/${room.piece}.jpg" alt="" loading="lazy">` : "";
  return `<a class="doorway ${side}" href="${roomLink(room)}">
    <span class="frame">${view}</span>
    <span class="doorway-text"><span>Sala ${room.number}</span> ${escapeHtml(room.topic.title)}</span>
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
        <p>Intento ${status.attempt} de ${status.attempts}: ${escapeHtml(status.step || "")}… (${escapeHtml(status.model || "")})</p>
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
  const rooms = museumRooms(data).filter((r) => r.key === key);
  const room = rooms.find((r) => r.topic.id === topicId);
  const { course, topic, number, exhibit, piece } = room;
  const works = data.entries.filter((e) => e.course === key && e.topics.includes(topicId));
  document.title = `${topic.title} · Museo de matemáticas`;

  const motion = wantsStillness() ? "" : "autoplay muted loop";
  const screen = piece
    ? `<video src="/pieces/${piece}.mp4" poster="/pieces/${piece}.jpg" ${motion} playsinline controls aria-label="${escapeHtml(topic.title)}"></video>`
    : `<div class="unfinished">Sala en montaje</div>`;
  const lesson = exhibit.lesson
    ? `<p>La lección completa en video: <a href="${RELEASE}" target="_blank" rel="noopener">${escapeHtml(LESSONS[exhibit.lesson])}</a>.</p>`
    : "";
  const week = topic.week ? `, semana ${topic.week}` : "";

  main.innerHTML = `
    <section class="wall" data-wing="${key}">
      <div class="wall-title"><span class="room-no">${number}</span><h1>${escapeHtml(topic.title)}</h1></div>
      <div class="hang">
        <div class="frame big" id="screen">${screen}</div>
        ${cartel(room)}
      </div>
      <nav class="enfilade" aria-label="Salas vecinas">
        ${doorway(rooms[number - 2], "previous")}
        ${doorway(rooms[number], "following")}
      </nav>
    </section>
    ${piece ? "" : `<section class="workshop" id="workshop" aria-live="polite"></section>`}
    <div class="page room-notes">
      <section class="reading">
        <h2>Dónde leerlo</h2>
        <ul>${books(topic, course)}</ul>
        ${lesson}
        <p><a href="/plan#ala-${key}">${escapeHtml(course.name)}${week}</a></p>
      </section>
      <section>
        <h2>Tareas en esta sala</h2>
        ${works.length
          ? `<ul class="works-grid">${works.map((work) => workCard(work)).join("")}</ul>`
          : `<p class="empty">Ninguna todavía. <a href="/upload?course=${key}">Sube una tarea</a> de este tema y queda colgada aquí.</p>`}
      </section>
    </div>`;

  if (!piece) {
    sceneModel = data.scene_model;
    refreshDraft();
  }
  const video = main.querySelector("video");
  if (video) showDuration(video);
}

load().catch((error) => {
  main.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
