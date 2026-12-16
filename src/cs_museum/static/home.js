import { cartel, escapeHtml, fetchJson, museumRooms, openDoors, roomLink, showDuration, standTall, wantsStillness, workCard } from "./common.js";

const walls = document.getElementById("walls");
const PATTERN = ["large", "pair", "medium", "pair", "wide", "pair", "large", "pair", "medium", "medium", "pair", "wide", "large", "pair", "medium"];

function withoutRepeats(rooms) {
  const seen = new Set();
  return rooms.filter((room) => room.piece && !seen.has(room.piece) && seen.add(room.piece));
}

function todaysPiece(room) {
  const motion = wantsStillness() ? "controls" : "autoplay muted loop";
  return `<div class="wall-title"><span class="room-no">${room.number}</span><h1><a href="${roomLink(room)}">${escapeHtml(room.topic.title)}</a></h1></div>
    <div class="hang">
      <div class="frame big"><video src="/pieces/${room.piece}.mp4" poster="/pieces/${room.piece}.jpg" ${motion} playsinline aria-label="${escapeHtml(room.topic.title)}"></video></div>
      ${cartel(room, `<p class="enter">La pieza de hoy. <a href="${roomLink(room)}">Entrar a la sala</a></p>`)}
    </div>`;
}

function frame(room) {
  return `<a class="frame" href="${roomLink(room)}" data-topic="${room.topic.id}" aria-label="Sala ${room.number}: ${escapeHtml(room.topic.title)}">
    <img src="/pieces/${room.piece}.jpg" alt="" loading="lazy">
  </a>`;
}

function salon(rooms) {
  const groups = [];
  let next = 0;
  for (let turn = 0; next < rooms.length; turn += 1) {
    const kind = PATTERN[turn % PATTERN.length];
    const count = kind === "pair" ? Math.min(2, rooms.length - next) : 1;
    const size = kind === "pair" && count === 1 ? "medium" : kind;
    groups.push(`<li class="group ${size}">${rooms.slice(next, next + count).map(frame).join("")}</li>`);
    next += count;
  }
  return `<ul class="salon">${groups.join("")}</ul>`;
}

function wall(key, course, rooms, pick) {
  const own = rooms.filter((room) => room.key === key);
  const hung = withoutRepeats(own).filter((room) => room !== pick);
  return `<section class="wall" data-wing="${key}">
    ${pick ? todaysPiece(pick) : ""}
    <header class="wall-head">
      <h2>${escapeHtml(course.name)}</h2>
      <a href="/plan#ala-${key}">${own.length} salas en el plano</a>
    </header>
    ${salon(hung)}
    <p class="hover-label" aria-hidden="true"></p>
  </section>`;
}

function followPointer(section, rooms) {
  const label = section.querySelector(".hover-label");
  const show = (event) => {
    const link = event.target.closest("a[data-topic]");
    label.classList.toggle("visible", Boolean(link));
    if (!link) return;
    const room = rooms.find((r) => r.key === section.dataset.wing && r.topic.id === link.dataset.topic);
    label.textContent = `${room.number}. ${room.topic.title}`;
  };
  section.addEventListener("pointerover", show);
  section.addEventListener("focusin", show);
  section.addEventListener("pointerleave", () => label.classList.remove("visible"));
}

function pieceOfTheDay(rooms) {
  const pieces = withoutRepeats(rooms);
  return pieces[Math.floor(Date.now() / 86400000) % pieces.length] ?? null;
}

async function load() {
  const data = await fetchJson("/api/museum");
  const rooms = museumRooms(data);
  openDoors(data.courses, pieceOfTheDay(rooms)?.key, (key) => {
    const pick = pieceOfTheDay(rooms.filter((room) => room.key === key));
    walls.innerHTML = wall(key, data.courses[key], rooms, pick);
    followPointer(walls.querySelector(".wall"), rooms);
    const video = walls.querySelector("video");
    if (!video) return;
    showDuration(video);
    standTall(video, pick.views);
    if (!wantsStillness()) {
      video.addEventListener("loadedmetadata", () => (video.currentTime = video.duration * 0.4), { once: true });
    }
  });
  const recent = [...data.entries].sort((a, b) => b.created.localeCompare(a.created)).slice(0, 4);
  if (recent.length) {
    document.getElementById("recent").innerHTML = recent
      .map((work) => workCard(work, data.courses[work.course]?.code))
      .join("");
    document.getElementById("recent-band").hidden = false;
  }
}

load().catch((error) => {
  walls.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
