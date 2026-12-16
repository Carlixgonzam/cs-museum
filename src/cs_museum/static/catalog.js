import { escapeHtml, fetchJson, museumRooms, paintingImage, roomLink } from "./common.js";

const form = document.getElementById("finder");
const input = document.getElementById("query");
const found = document.getElementById("found");
const results = document.getElementById("results");
const list = document.getElementById("list");

function plain(text) {
  return text.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
}

function wordsOf(query) {
  return plain(query)
    .split(/[^\p{L}\p{N}φ*+-]+/u)
    .filter(Boolean)
    .map((word) => (word.length > 4 ? word.replace(/(?<=[dlnrz])es$|s$/, "") : word));
}

function roomSign(room) {
  return `<span class="room-sign" data-wing="${room.key}">${room.number}</span>`;
}

function line(room) {
  return `<li><a href="${roomLink(room)}" aria-label="${escapeHtml(`${room.topic.title}. ${room.course.name}, sala ${room.number}`)}">${roomSign(room)}<span>${escapeHtml(room.topic.title)}</span></a></li>`;
}

function finding(room) {
  return `<li><a class="finding" href="${roomLink(room)}">
    <span class="frame">${paintingImage(room)}</span>
    <span class="finding-text"><b>${escapeHtml(room.topic.title)}</b>${room.note ? `<span>${escapeHtml(room.note)}</span>` : ""}</span>
  </a></li>`;
}

function drawList(rooms, courses) {
  const letters = new Map();
  for (const room of [...rooms].sort((a, b) => a.topic.title.localeCompare(b.topic.title, "es"))) {
    const letter = plain(room.topic.title)[0].toUpperCase();
    letters.set(letter, [...(letters.get(letter) ?? []), room]);
  }
  const legend = Object.entries(courses)
    .map(([key, course]) => `<li><a href="/#ala-${key}"><span class="room-sign" data-wing="${key}"></span>${escapeHtml(course.name)}</a></li>`)
    .join("");
  const jumps = [...letters.keys()].map((letter) => `<a href="#letra-${letter}">${letter}</a>`).join("");
  const groups = [...letters]
    .map(([letter, own]) => `<section class="letter" id="letra-${letter}"><h2>${letter}</h2><ul>${own.map(line).join("")}</ul></section>`)
    .join("");
  list.innerHTML = `<ul class="legend" aria-label="Color de cada curso">${legend}</ul>
    <nav class="jumps" aria-label="Letras">${jumps}</nav>
    <div class="letters">${groups}</div>`;
}

function search(rooms, query) {
  const words = wordsOf(query);
  const has = (text) => words.every((word) => text.includes(word));
  const shown = [];
  const mentioned = [];
  for (const room of rooms) {
    if (has(room.titleText)) shown.push(room);
    else if (has(room.ownText)) shown.push({ ...room, note: has(room.courseText) ? "" : [room.exhibit.origin, room.exhibit.date].filter(Boolean).join(", ") });
    else if (has(room.fullText)) mentioned.push(room);
  }
  return { shown, mentioned };
}

function count(number, one, many) {
  return number === 1 ? `1 ${one}` : `${number} ${many}`;
}

function drawResults(rooms, courses, query) {
  const asking = wordsOf(query).length > 0;
  list.hidden = asking;
  results.hidden = !asking;
  if (!asking) {
    found.textContent = "";
    results.innerHTML = "";
    return;
  }
  const { shown, mentioned } = search(rooms, query);
  const wings = Object.keys(courses).filter((key) => shown.some((room) => room.key === key));
  const walls = wings
    .map((key) => `<section class="wall found-wall" data-wing="${key}">
      <h2>${escapeHtml(courses[key].name)}</h2>
      <ul class="findings">${shown.filter((room) => room.key === key).map(finding).join("")}</ul>
    </section>`)
    .join("");
  const others = mentioned.length
    ? `<section class="page mentions"><h2>${shown.length ? "También lo mencionan" : "Lo mencionan"}</h2><ul>${mentioned.map(line).join("")}</ul></section>`
    : "";
  results.innerHTML = walls + others;
  if (shown.length) found.textContent = `${count(shown.length, "sala", "salas")} en ${count(wings.length, "curso", "cursos")}`;
  else if (mentioned.length) found.textContent = "Ninguna sala lleva ese nombre, pero sí lo mencionan.";
  else found.textContent = `Ninguna sala habla de «${query.trim()}». Prueba con una palabra más corta.`;
}

async function load() {
  const data = await fetchJson("/api/museum");
  const rooms = museumRooms(data).map((room) => {
    const titleText = plain(room.topic.title);
    const courseText = plain(`${room.course.name} ${room.course.code}`);
    const ownText = `${titleText} ${plain(room.exhibit.origin ?? "")} ${courseText}`;
    return { ...room, titleText, courseText, ownText, fullText: `${ownText} ${plain(room.exhibit.text ?? "")}` };
  });
  drawList(rooms, data.courses);
  input.value = new URLSearchParams(location.search).get("q") ?? "";
  const answer = () => {
    const query = input.value;
    history.replaceState(null, "", query.trim() ? `/catalog?q=${encodeURIComponent(query.trim())}` : `/catalog${location.hash}`);
    drawResults(rooms, data.courses, query);
  };
  input.addEventListener("input", answer);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    input.blur();
  });
  drawResults(rooms, data.courses, input.value);
  if (location.hash) document.querySelector(location.hash)?.scrollIntoView();
  else if (matchMedia("(hover: hover)").matches) input.focus();
}

load().catch((error) => {
  found.textContent = error.message;
});
