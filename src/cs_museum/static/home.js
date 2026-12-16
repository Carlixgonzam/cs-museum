import { cartel, escapeHtml, fetchJson, museumRooms, openDoors, roomLink, showDuration, standTall, wantsStillness, workCard } from "./common.js";
import { salon } from "./salon.js";

const walls = document.getElementById("walls");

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

function wall(key, course, rooms, pick) {
  const own = rooms.filter((room) => room.key === key);
  const hung = withoutRepeats(own).filter((room) => room !== pick);
  return `<section class="wall" data-wing="${key}">
    ${pick ? todaysPiece(pick) : ""}
    <header class="wall-head">
      <h2>${escapeHtml(course.name)}</h2>
      <a href="/plan#ala-${key}">${own.length} salas en el plano</a>
    </header>
    <div class="salon">${salon(hung)}</div>
  </section>`;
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
