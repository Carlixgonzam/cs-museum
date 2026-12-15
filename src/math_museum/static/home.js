import { escapeHtml, fetchJson, museumRooms, workCard } from "./common.js";
import { renderLatex } from "./render.js";

const hero = document.getElementById("hero");

function firstSentence(text) {
  return (text ?? "").split(/(?<=\.)\s/)[0];
}

function roomLink(room) {
  return `/room/${room.key}/${room.topic.id}`;
}

function featured(rooms) {
  const seen = new Set();
  return rooms.filter((room) => room.piece && !seen.has(room.piece) && seen.add(room.piece));
}

function drawHero(pick, rooms, entries) {
  const open = rooms.filter((room) => room.piece).length;
  const works = entries.length === 1 ? "1 tarea en el archivo" : `${entries.length} tareas en el archivo`;
  hero.innerHTML = `
    <video src="/pieces/${pick.piece}.mp4" poster="/pieces/${pick.piece}.jpg" autoplay muted loop playsinline aria-hidden="true"></video>
    <div class="hero-text">
      <div>
        <span class="kicker">Pieza del día · <a href="${roomLink(pick)}">Sala ${pick.number}, ala ${pick.course.code}</a></span>
        <h1>${escapeHtml(pick.topic.title)}</h1>
        <p class="hero-status"><span class="status">Abierto</span> · ${open} de ${rooms.length} salas con pieza · ${works}</p>
      </div>
      <div class="hero-actions">
        <a class="button primary-action" href="${roomLink(pick)}">Entrar a la sala</a>
        <a class="button" href="/plan">Recorrer el plano</a>
      </div>
    </div>`;
}

function card(room) {
  return `<li class="card"><a href="${roomLink(room)}">
    <img src="/pieces/${room.piece}.jpg" alt="" loading="lazy">
    <span class="tag">Sala ${room.number} · Ala ${room.course.code}</span>
    <h3>${escapeHtml(room.topic.title)}</h3>
    <div class="blurb">${renderLatex(firstSentence(room.exhibit.text))}</div>
  </a></li>`;
}

function wingCard(key, course, rooms) {
  const own = rooms.filter((room) => room.key === key);
  const open = own.filter((room) => room.piece).length;
  const weeks = own.map((room) => room.topic.week).filter(Boolean);
  const books = Object.keys(course.books).join(", ");
  return `<article class="wing-card">
    <span class="kicker">Ala ${course.code}</span>
    <h3>${escapeHtml(course.name)}</h3>
    <p class="facts">${own.length} salas, ${open} con pieza · semanas ${Math.min(...weeks)} a ${Math.max(...weeks)} · ${escapeHtml(books)}</p>
    <a class="arrow-link" href="/plan#ala-${key}">Recorrer el ala</a>
  </article>`;
}

async function load() {
  const data = await fetchJson("/api/museum");
  const rooms = museumRooms(data);
  const pieces = featured(rooms);
  const day = Math.floor(Date.now() / 86400000);
  if (pieces.length) drawHero(pieces[day % pieces.length], rooms, data.entries);
  else hero.hidden = true;
  const count = Math.max(0, Math.min(6, pieces.length - 1));
  const shown = Array.from({ length: count }, (_, i) => pieces[(day + 1 + i) % pieces.length]);
  document.getElementById("featured").innerHTML = shown.map(card).join("");
  document.getElementById("wings").innerHTML = Object.entries(data.courses)
    .map(([key, course]) => wingCard(key, course, rooms))
    .join("");
  const recent = [...data.entries].sort((a, b) => b.created.localeCompare(a.created)).slice(0, 4);
  if (recent.length) {
    document.getElementById("recent").innerHTML = recent
      .map((work) => workCard(work, data.courses[work.course]?.code))
      .join("");
    document.getElementById("recent-band").hidden = false;
  }
}

load().catch((error) => {
  hero.outerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
});
