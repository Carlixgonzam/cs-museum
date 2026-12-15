import { escapeHtml, fetchJson } from "./common.js";

const wings = document.getElementById("wings");
const ROOM_W = 200;
const PAD = 24;
const DOOR = 34;
const WIDE = { cols: 5, height: 150, size: 13, lead: 16, limit: 22 };
const MEDIUM = { ...WIDE, cols: 3 };
const NARROW = { cols: 2, height: 184, size: 15.5, lead: 18, limit: 18 };
let data = null;
let layout = null;
let view = "plan";

function layoutFor(width) {
  if (width < 520) return NARROW;
  if (width < 900) return MEDIUM;
  return WIDE;
}

function wrap(text, limit) {
  const lines = [];
  let line = "";
  for (const word of text.split(" ")) {
    if (line && (line + " " + word).length > limit) {
      lines.push(line);
      line = word;
    } else {
      line = line ? line + " " + word : word;
    }
  }
  return line ? [...lines, line] : lines;
}

function place(index) {
  const row = Math.floor(index / layout.cols);
  const step = index % layout.cols;
  const col = row % 2 === 0 ? step : layout.cols - 1 - step;
  return { row, col, x: PAD + col * ROOM_W, y: PAD + 30 + row * layout.height };
}

function routeY(spot) {
  return spot.y + layout.height - 36;
}

function opening(x, y) {
  return `<path d="M${x} ${y} H${x + DOOR}" class="opening" stroke-width="5"/>
    <path class="door" d="M${x} ${y - 5} V${y + 5} M${x + DOOR} ${y - 5} V${y + 5}"/>`;
}

function door(a, b) {
  if (a.row === b.row) {
    const x = Math.max(a.x, b.x);
    const y = routeY(a) - DOOR / 2;
    return {
      points: [[x, routeY(a)]],
      svg: `<path d="M${x} ${y} V${y + DOOR}" class="opening" stroke-width="5"/>
        <path class="door" d="M${x} ${y} L${x - DOOR} ${y}"/>
        <path class="door" d="M${x - DOOR} ${y} A${DOOR} ${DOOR} 0 0 0 ${x} ${y + DOOR}" stroke-dasharray="2 3"/>`,
    };
  }
  const left = a.col === 0;
  const x = left ? a.x + 4 : a.x + ROOM_W - 4 - DOOR;
  const line = left ? a.x + 10 : a.x + ROOM_W - 10;
  return { points: [[line, routeY(a)], [line, routeY(b)]], svg: opening(x, b.y) };
}

function room(topic, index, spot, key) {
  const exhibit = data.exhibits[topic.id] ?? {};
  const piece = Boolean(exhibit.piece && data.pieces.includes(exhibit.piece));
  const works = data.entries.filter((e) => e.course === key && e.topics.includes(topic.id)).length;
  const lines = wrap(topic.title, layout.limit)
    .map((line, i) => `<tspan x="${spot.x + 16}" dy="${i === 0 ? 0 : layout.lead}">${escapeHtml(line)}</tspan>`)
    .join("");
  const week = topic.week ? `sem. ${topic.week}` : "";
  const worksText = works ? `<tspan class="works">${works === 1 ? "1 tarea" : `${works} tareas`}</tspan>` : "";
  const hatch = piece
    ? ""
    : `<rect x="${spot.x + 2}" y="${spot.y + 2}" width="${ROOM_W - 4}" height="${layout.height - 4}" fill="url(#hatch-${key})" opacity="0.22"/>`;
  return `<a href="/room/${key}/${topic.id}" aria-label="Sala ${index + 1}: ${escapeHtml(topic.title)}${piece ? "" : ", en montaje"}">
    ${hatch}
    <rect class="room-hit" x="${spot.x}" y="${spot.y}" width="${ROOM_W}" height="${layout.height}"/>
    <circle cx="${spot.x + 24}" cy="${spot.y + 24}" r="12" class="room-badge"/>
    <text class="room-number" x="${spot.x + 24}" y="${spot.y + 28}" text-anchor="middle">${index + 1}</text>
    <text class="room-title" x="${spot.x + 16}" y="${spot.y + 60}" font-size="${layout.size}">${lines}</text>
    <text class="room-foot" x="${spot.x + 16}" y="${spot.y + layout.height - 12}">${week}${week && worksText ? ", " : ""}${worksText}</text>
  </a>`;
}

function plan(key, course) {
  const topics = course.topics;
  const spots = topics.map((_, i) => place(i));
  const rows = Math.ceil(topics.length / layout.cols);
  const width = PAD * 2 + layout.cols * ROOM_W;
  const height = PAD * 2 + 30 + rows * layout.height;
  const walls = spots
    .map((s) => `<rect x="${s.x}" y="${s.y}" width="${ROOM_W}" height="${layout.height}" fill="none"/>`)
    .join("");
  const doors = spots.slice(1).map((s, i) => door(spots[i], s));
  const first = spots[0];
  const last = spots[spots.length - 1];
  const route = [
    [first.x + 10, first.y - 26],
    [first.x + 10, routeY(first)],
    ...doors.flatMap((d) => d.points),
    [last.x + ROOM_W / 2, routeY(last)],
  ]
    .map(([x, y], i) => `${i ? "L" : "M"}${x} ${y}`)
    .join(" ");
  return `<svg class="plan" viewBox="0 0 ${width} ${height}" role="group" aria-label="Plano del ala ${course.code}">
    <defs>
      <pattern id="hatch-${key}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
        <line x1="0" y1="0" x2="0" y2="7" stroke="var(--ink)" stroke-width="1"/>
      </pattern>
    </defs>
    <text class="entrance" x="${first.x + 46}" y="${first.y - 12}">entrada</text>
    <g class="partition" stroke-width="3">${walls}</g>
    ${opening(first.x + 4, first.y)}
    ${doors.map((d) => d.svg).join("")}
    <path class="route" d="${route}"/>
    ${topics.map((t, i) => room(t, i, spots[i], key)).join("")}
  </svg>`;
}

function table(key, course) {
  const rows = course.topics
    .map((topic, index) => {
      const exhibit = data.exhibits[topic.id] ?? {};
      const piece = Boolean(exhibit.piece && data.pieces.includes(exhibit.piece));
      const works = data.entries.filter((e) => e.course === key && e.topics.includes(topic.id)).length;
      return `<tr>
        <td>${index + 1}</td>
        <td><a href="/room/${key}/${topic.id}">${escapeHtml(topic.title)}</a></td>
        <td class="optional">${topic.week ?? ""}</td>
        <td class="${piece ? "" : "closed"}">${piece ? "Pieza animada" : "En montaje"}</td>
        <td class="optional">${works || ""}</td>
      </tr>`;
    })
    .join("");
  return `<table class="room-table">
    <thead><tr><th>Sala</th><th>Tema</th><th class="optional">Semana</th><th>Estado</th><th class="optional">Tareas</th></tr></thead>
    <tbody>${rows}</tbody>
  </table>`;
}

function draw(force = false) {
  const next = layoutFor(wings.clientWidth);
  if (next === layout && !force) return;
  layout = next;
  const unfinished = Object.values(data.courses).some((course) =>
    course.topics.some((t) => !data.pieces.includes(data.exhibits[t.id]?.piece)),
  );
  document.getElementById("legend-unfinished").hidden = !unfinished;
  wings.innerHTML = Object.entries(data.courses)
    .map(([key, course]) => {
      const open = course.topics.filter((t) => data.pieces.includes(data.exhibits[t.id]?.piece)).length;
      return `<section class="wing" id="ala-${key}" data-wing="${key}">
        <header class="wing-head">
          <h2>${escapeHtml(course.name)}</h2>
          <span class="count">${course.code}, ${course.topics.length} salas${open < course.topics.length ? `, ${open} con pieza` : ""}</span>
        </header>
        ${view === "plan" ? plan(key, course) : table(key, course)}
      </section>`;
    })
    .join("");
}

const switches = document.querySelectorAll("[data-view]");
switches.forEach((button) =>
  button.addEventListener("click", () => {
    view = button.dataset.view;
    switches.forEach((other) => other.setAttribute("aria-pressed", String(other === button)));
    draw(true);
  }),
);

fetchJson("/api/museum")
  .then((museum) => {
    data = museum;
    draw();
    document.getElementById(location.hash.slice(1))?.scrollIntoView();
    new ResizeObserver(() => draw()).observe(wings);
  })
  .catch((error) => {
    wings.innerHTML = `<p class="message error">${escapeHtml(error.message)}</p>`;
  });
