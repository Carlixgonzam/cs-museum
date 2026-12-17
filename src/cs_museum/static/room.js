import { cartel, escapeHtml, fetchJson, keptWork, museumRooms, paintingImage, roomLink, routeStops, showDuration, standTall, wantsStillness } from "./common.js";
import { canTouch, openBoard } from "./touch/board.js";

const main = document.getElementById("room");
const [key, topicId] = location.pathname.split("/room/")[1].split("/");
const RELEASE = "https://github.com/Carlixgonzam/manim-clases/releases/latest";
const LESSONS = {
  1: "Divisibilidad, Euclides y el teorema fundamental",
  2: "Bézout e inversos modulares",
  3: "Congruencias, residuo chino, Fermat y Wilson",
  4: "La φ de Euler y RSA",
};
const ON_SHELF = 6;

function book(ref, course) {
  const citation = course.books[ref.book] ?? ref.book;
  const [author, title, ...edition] = citation.split(", ");
  const cloth = Object.keys(course.books).indexOf(ref.book) % 3;
  const numbered = /^\d/.test(ref.sections);
  const plural = /[,–-]/.test(ref.sections) ? "Secciones " : "Sección ";
  const cover = title
    ? `<span class="book-author">${escapeHtml(author)}</span><span class="book-title">${escapeHtml(title)}</span>`
    : `<span class="book-title">${escapeHtml(author)}</span>`;
  return `<li class="kept">
    <span class="standing"><span class="book cloth-${cloth}">${cover}</span></span>
    <span class="kept-label">
      ${ref.sections ? `<span class="kept-title">${numbered ? plural : ""}${escapeHtml(ref.sections)}</span>` : ""}
      <span>${escapeHtml(edition.join(", "))}</span>
    </span>
  </li>`;
}

function emptySpot() {
  return `<li><a class="kept" href="/upload?course=${key}">
    <span class="standing"><span class="free-spot"></span></span>
    <span class="kept-label"><span class="kept-title">Sube una tarea</span><span>Si es de este tema, queda aquí.</span></span>
  </a></li>`;
}

function shelf(topic, course, works, uploads) {
  const recent = [...works].sort((a, b) => b.created.localeCompare(a.created)).slice(0, ON_SHELF);
  const rest = works.length > recent.length
    ? `<p class="shelf-more"><a href="/archive#ala-${key}">Las ${works.length} tareas de esta sala están en el archivo</a></p>`
    : "";
  return `<div class="room-shelf">
    <ul class="shelf" aria-label="Libros y tareas de esta sala">${topic.refs.map((ref) => book(ref, course)).join("")}${recent.map(keptWork).join("")}${works.length || !uploads ? "" : emptySpot()}</ul>
    ${rest}
  </div>`;
}

function portal(room, side, route) {
  if (!room) return `<span class="portal-gap"></span>`;
  const view = room.piece ? `<span class="frame">${paintingImage(room)}</span>` : "";
  return `<a class="portal ${side}" data-wing="${room.key}" href="${roomLink(room)}${route ? `?route=${route}` : ""}">
    <span class="portal-view">${view}</span>
    <span class="portal-text"><span class="portal-number">${room.number}</span> ${escapeHtml(room.topic.title)}</span>
  </a>`;
}

function controls(piece) {
  const touch = canTouch(piece) ? `<button type="button" class="touch-button" data-player="touch">Tocar la pieza</button>` : "";
  return `<div class="player">
    <button type="button" data-player="toggle">Pausar</button>
    <input type="range" min="0" max="1000" value="0" aria-label="Momento de la animación">
    <button type="button" data-player="full">Pantalla completa</button>
    ${touch}
  </div>
  ${touch ? `<div class="touch-row" hidden>
    <p role="status"></p>
    <div class="touch-actions"><button type="button" data-player="watch">Volver a la animación</button></div>
  </div>` : ""}`;
}

function runPlayer(video) {
  const player = main.querySelector(".player");
  const toggle = player.querySelector('[data-player="toggle"]');
  const full = player.querySelector('[data-player="full"]');
  const slider = player.querySelector("input");
  const show = () => {
    toggle.textContent = video.paused ? "Ver" : "Pausar";
  };
  const follow = () => {
    if (video.duration) {
      slider.value = (video.currentTime / video.duration) * 1000;
      slider.style.setProperty("--seen", `${slider.value / 10}%`);
    }
    if (!video.paused) requestAnimationFrame(follow);
  };
  const press = () => {
    if (video.closest(".touching")) return;
    if (video.paused) video.play();
    else video.pause();
  };
  toggle.addEventListener("click", press);
  video.closest(".frame").addEventListener("click", press);
  video.addEventListener("play", () => {
    show();
    follow();
  });
  video.addEventListener("pause", show);
  video.addEventListener("seeked", follow);
  slider.addEventListener("input", () => {
    video.pause();
    video.currentTime = (slider.value / 1000) * video.duration;
  });
  full.hidden = !video.requestFullscreen && !video.webkitEnterFullscreen;
  full.addEventListener("click", () => (video.requestFullscreen ? video.requestFullscreen() : video.webkitEnterFullscreen()));
  show();
  follow();
}

function offerTouch(piece, video) {
  const player = main.querySelector(".player");
  const row = main.querySelector(".touch-row");
  if (!row) return;
  const frame = video.closest(".frame");
  let close = null;
  const open = async () => {
    if (close) return;
    close = () => {};
    video.pause();
    frame.classList.add("touching");
    player.hidden = true;
    row.hidden = false;
    close = await openBoard(piece, frame, row.querySelector("p"), row.querySelector(".touch-actions"));
    const { top, bottom } = frame.getBoundingClientRect();
    if (top < 0 || bottom > innerHeight) frame.scrollIntoView({ block: "start", behavior: wantsStillness() ? "instant" : "smooth" });
  };
  player.querySelector('[data-player="touch"]').addEventListener("click", open);
  row.querySelector('[data-player="watch"]').addEventListener("click", () => {
    close();
    close = null;
    frame.classList.remove("touching");
    player.hidden = false;
    row.hidden = true;
    video.play();
  });
  if (location.hash === "#tocar" || new URLSearchParams(location.search).get("route") === "tocar") open();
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
  const everyRoom = museumRooms(data);
  const rooms = everyRoom.filter((r) => r.key === key);
  const room = rooms.find((r) => r.topic.id === topicId);
  const { course, topic, number, exhibit, piece } = room;
  const works = data.entries.filter((e) => e.course === key && e.topics.includes(topicId));
  document.title = `${topic.title} · CS Museum`;

  const motion = wantsStillness() ? "" : "autoplay";
  const screen = piece
    ? `<video src="/pieces/${piece}.mp4" poster="/pieces/${piece}.jpg" ${motion} muted loop playsinline aria-label="${escapeHtml(topic.title)}"></video>`
    : `<div class="unfinished">Sala en montaje</div>`;
  const lesson = exhibit.lesson
    ? `<p>Lección completa: <a href="${RELEASE}" target="_blank" rel="noopener">${escapeHtml(LESSONS[exhibit.lesson])}</a></p>`
    : "";
  const twins = piece ? everyRoom.filter((r) => r.piece === piece && r !== room) : [];
  const alsoIn = twins.length
    ? `<p>También cuelga en ${twins
        .map((r) => `<a href="${roomLink(r)}">${r.key === key ? "" : `${escapeHtml(r.course.name)}, `}sala ${r.number}</a>`)
        .join(" y ")}</p>`
    : "";
  const walked = new URLSearchParams(location.search).get("route");
  const route = data.routes[walked];
  const stops = route ? routeStops(route, everyRoom) : [];
  const step = stops.findIndex((place) => place.room === room);
  const onRoute = step >= 0;
  const before = onRoute ? stops[step - 1]?.room : rooms[number - 2];
  const after = onRoute ? stops[step + 1]?.room : rooms[number];
  const passing = Object.entries(data.routes).filter(([id, { stops: places }]) => !(onRoute && id === walked) && places.some(([k, t]) => k === key && t === topicId));
  const alongRoutes = passing.length
    ? `<p>${passing.length === 1 ? "Está en el recorrido" : "Está en los recorridos"} ${passing.map(([id, { title }]) => `<a href="/routes#${id}">${escapeHtml(title)}</a>`).join(" y ")}</p>`
    : "";
  const place = onRoute
    ? `<p class="route-place"><a href="/routes#${walked}">${escapeHtml(route.title)}</a>, parada ${step + 1} de ${stops.length}. ${escapeHtml(stops[step].line)}</p>`
    : "";
  const more = lesson || alsoIn || alongRoutes ? `<div class="cartel-more">${lesson}${alsoIn}${alongRoutes}</div>` : "";
  const week = topic.week ? `, semana ${topic.week}` : "";

  main.innerHTML = `
    <section class="wall gallery" data-wing="${key}">
      <div class="wall-title"><span class="room-no">${number}</span><h1>${escapeHtml(topic.title)}</h1></div>
      <p class="room-place"><a href="/plan#ala-${key}">${escapeHtml(course.name)}${week}</a></p>
      ${place}
      <div class="hang">
        <div>
          <div class="frame big" id="screen">${screen}</div>
          ${piece ? controls(piece) : ""}
        </div>
        ${cartel(room, more)}
      </div>
      <div class="lower-wall">
        ${portal(before, "previous", onRoute && walked)}
        ${shelf(topic, course, works, data.uploads)}
        ${portal(after, "following", onRoute && walked)}
      </div>
    </section>
    <div class="floor" data-wing="${key}"></div>
    ${piece ? "" : `<section class="workshop" id="workshop" aria-live="polite"></section>`}`;

  if (!piece) {
    sceneModel = data.scene_model;
    refreshDraft();
    return;
  }
  const video = main.querySelector("video");
  showDuration(video);
  standTall(video, room.views);
  runPlayer(video);
  offerTouch(piece, video);
}

load().catch((error) => {
  main.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
