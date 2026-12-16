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
      const painting = piece ? (data.paintings[piece] ?? null) : null;
      return { key, course, topic, index, number: index + 1, exhibit, piece, painting, views: data.views[piece] ?? null };
    }),
  );
}

export function paintingImage(room) {
  const folder = room.painting ? "/pieces/wall" : "/pieces";
  const [width, height] = room.painting ?? [16, 9];
  return `<img src="${folder}/${room.piece}.jpg" width="${width}" height="${height}" style="--shape: ${width} / ${height}" alt="" loading="lazy">`;
}

export function routeStops(route, rooms) {
  return route.stops.map(([key, topic, line]) => ({ line, room: rooms.find((room) => room.key === key && room.topic.id === topic) }));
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

export function standTall(video, views) {
  if (!views) return;
  const frame = video.closest(".frame");
  const upright = matchMedia("(max-width: 700px) and (orientation: portrait)");
  const canvas = document.createElement("canvas");
  const poster = new Image();
  const pen = canvas.getContext("2d");
  canvas.setAttribute("aria-hidden", "true");
  frame.append(canvas);
  if (video.controls) canvas.addEventListener("click", () => (video.paused ? video.play() : video.pause()));

  const draw = () => {
    if (!upright.matches) return;
    const across = Math.round(frame.clientWidth * devicePixelRatio);
    const space = across * 0.035;
    const places = views.map(([left, top, right, bottom]) => {
      const scale = Math.min(across / (right - left), across / 720, (across * 0.96) / (bottom - top));
      return { left, top, width: right - left, height: bottom - top, scale };
    });
    const tall = Math.round(places.reduce((sum, place) => sum + place.height * place.scale + space, space));
    if (canvas.width !== across || canvas.height !== tall) {
      canvas.width = across;
      canvas.height = tall;
    }
    const ready = video.readyState >= 2;
    const source = ready ? video : poster;
    if (!ready && !poster.naturalWidth) return;
    pen.fillStyle = "#000";
    pen.fillRect(0, 0, across, tall);
    let level = space;
    for (const { left, top, width, height, scale } of places) {
      pen.drawImage(source, left, top, width, height, (across - width * scale) / 2, level, width * scale, height * scale);
      level += height * scale + space;
    }
  };
  const follow = () => {
    draw();
    if (upright.matches && !video.paused && video.isConnected) requestAnimationFrame(follow);
  };
  const turn = () => {
    frame.classList.toggle("tall", upright.matches);
    follow();
  };
  for (const moment of ["loadeddata", "seeked", "play"]) video.addEventListener(moment, follow);
  upright.addEventListener("change", turn);
  poster.addEventListener("load", draw);
  poster.src = video.poster;
  turn();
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

function wingInAddress(keys) {
  const asked = location.hash.replace("#ala-", "");
  return keys.includes(asked) ? asked : null;
}

export function lastWing() {
  return localStorage.getItem("lastWing");
}

export function openDoors(courses, start, show, note = () => "") {
  const doors = document.getElementById("doors");
  const keys = Object.keys(courses);
  const first = wingInAddress(keys) ?? (keys.includes(start) ? start : keys[0]);
  let current = null;

  doors.innerHTML = keys
    .map((key) => `<a href="#ala-${key}" data-wing="${key}"><span>${escapeHtml(courses[key].name)}</span></a>`)
    .join("");

  const writeNotes = () => {
    for (const door of doors.children) {
      const text = note(door.dataset.wing);
      door.querySelector("small")?.remove();
      if (text) door.insertAdjacentHTML("beforeend", `<small>${escapeHtml(text)}</small>`);
    }
  };

  const enter = (key) => {
    current = key;
    localStorage.setItem("lastWing", key);
    doors.dataset.wing = key;
    for (const door of doors.children) {
      if (door.dataset.wing === key) door.setAttribute("aria-current", "true");
      else door.removeAttribute("aria-current");
    }
    const open = doors.querySelector("[aria-current]");
    doors.scrollLeft = open.offsetLeft - (doors.clientWidth - open.offsetWidth) / 2;
    const top = doors.nextElementSibling.offsetTop - doors.offsetHeight;
    if (scrollY > top) scrollTo({ top, behavior: "instant" });
    show(key);
  };

  const walk = () => {
    const next = wingInAddress(keys) ?? first;
    if (next === current) return;
    if (wantsStillness()) {
      enter(next);
      return;
    }
    const side = keys.indexOf(next) > keys.indexOf(current) ? 1 : -1;
    const wing = doors.nextElementSibling;
    const behind = wing.cloneNode(true);
    behind.removeAttribute("id");
    behind.className = "left-behind";
    behind.setAttribute("aria-hidden", "true");
    behind.inert = true;
    behind.style.top = `${wing.offsetTop}px`;
    enter(next);
    document.querySelectorAll(".left-behind").forEach((old) => old.remove());
    document.body.append(behind);
    const pace = { duration: 520, easing: "cubic-bezier(0.5, 0, 0.2, 1)" };
    const arriving = wing.animate([{ transform: `translateX(${side * 100}%)` }, { transform: "none" }], pace);
    const leaving = behind.animate([{ transform: "none" }, { transform: `translateX(${side * -100}%)` }], pace);
    arriving.startTime = leaving.startTime = document.timeline.currentTime;
    leaving.onfinish = () => behind.remove();
  };

  addEventListener("hashchange", walk);
  writeNotes();
  enter(first);
  return {
    refresh: () => {
      writeNotes();
      show(current);
    },
  };
}
