import { escapeHtml, fetchJson, museumRooms, roomLink } from "./common.js";

const wings = document.getElementById("wings");
const OUTER = 12;
const INNER = 8;
const DOOR = 34;
const SIDE = 248;
const EDGE = OUTER - INNER / 2;
let data = null;
let rooms = [];
let drawnWidth = 0;

const sum = (numbers) => numbers.reduce((a, b) => a + b, 0);

function linesOf(room, width) {
  return Math.ceil((room.topic.title.length * 8.6) / width);
}

function share(total, weights) {
  const whole = sum(weights);
  return weights.map((weight) => (total * weight) / whole);
}

function widthsFor(row, total) {
  return share(total, row.map((room) => 34 + Math.min(room.topic.title.length, 64)));
}

function rowHeight(row, widths) {
  return Math.max(...row.map((room, i) => 92 + linesOf(room, widths[i] - 40) * 21));
}

function layRow(row, top, total, backwards) {
  const widths = widthsFor(row, total);
  const height = rowHeight(row, widths);
  let left = backwards ? EDGE + total : EDGE;
  const cells = row.map((room, i) => {
    if (backwards) left -= widths[i];
    const cell = { room, x: left, y: top, w: widths[i], h: height };
    if (!backwards) left += widths[i];
    return cell;
  });
  return { cells, height };
}

function layColumn(column, x, top, height, upwards) {
  const heights = share(height, column.map((room) => 44 + linesOf(room, SIDE - 80) * 20));
  let y = upwards ? top + height : top;
  return column.map((room, i) => {
    if (upwards) y -= heights[i];
    const cell = { room, x, y, w: SIDE, h: heights[i], side: true };
    if (!upwards) y += heights[i];
    return cell;
  });
}

function doorBetween(a, b) {
  if (Math.abs(a.y - b.y) < 1 && !a.side && !b.side) {
    return { x: Math.max(a.x, b.x) - INNER / 2 - 1, y: a.y + a.h - 30 - DOOR, w: INNER + 2, h: DOOR };
  }
  const left = Math.max(a.x, b.x);
  const right = Math.min(a.x + a.w, b.x + b.w);
  const x = left < EDGE + 1 ? left + 28 : right - 28 - DOOR;
  return { x, y: Math.max(a.y, b.y) - INNER / 2 - 1, w: DOOR, h: INNER + 2 };
}

function aroundCourt(own, width) {
  const total = width - EDGE * 2;
  const across = Math.min(Math.floor(total / 180), Math.ceil(own.length / 4));
  const beside = own.length - across * 2;
  const right = Math.ceil(beside / 2);
  const parts = [own.slice(0, across), own.slice(across, across + right), own.slice(across + right, across * 2 + right), own.slice(across * 2 + right)];
  const needed = (column) => sum(column.map((room) => 48 + linesOf(room, SIDE - 80) * 21));
  const middle = Math.max(needed(parts[1]), needed(parts[3]), 610);
  const top = layRow(parts[0], EDGE, total, false);
  const start = EDGE + top.height;
  const bottom = layRow(parts[2], start + middle, total, true);
  const cells = [
    ...top.cells,
    ...layColumn(parts[1], EDGE + total - SIDE, start, middle, false),
    ...bottom.cells,
    ...layColumn(parts[3], EDGE, start, middle, true),
  ];
  const last = cells.at(-1);
  return {
    cells,
    height: start + middle + bottom.height + EDGE,
    court: { x: EDGE + SIDE, y: start, w: total - SIDE * 2, h: middle },
    courtDoor: { x: EDGE + SIDE - INNER / 2 - 1, y: last.y + last.h / 2 - DOOR / 2, w: INNER + 2, h: DOOR },
  };
}

function inRows(own, width) {
  const total = width - EDGE * 2;
  const across = width < 620 ? 2 : 3;
  const cells = [];
  let y = EDGE;
  for (let i = 0; i < own.length; i += across) {
    const row = layRow(own.slice(i, i + across), y, total, (i / across) % 2 === 1);
    cells.push(...row.cells);
    y += row.height;
  }
  return { cells, height: y + EDGE };
}

function box({ x, y, w, h }, inset = 0) {
  return `style="left:${x + inset}px;top:${y + inset}px;width:${w - inset * 2}px;height:${h - inset * 2}px"`;
}

function roomCell(cell) {
  const { room } = cell;
  const works = data.entries.filter((entry) => entry.course === room.key && entry.topics.includes(room.topic.id)).length;
  const foot = [room.topic.week ? `semana ${room.topic.week}` : "", room.piece ? "" : "en montaje"].filter(Boolean).join(", ");
  const hung = works ? `<b>${works === 1 ? "1 tarea" : `${works} tareas`}</b>` : "";
  return `<li><a class="plan-room ${cell.side ? "beside" : ""} ${room.piece ? "" : "closed"}" href="${roomLink(room)}" data-number="${room.number}" ${box(cell, INNER / 2)}>
    <span class="plan-number">${room.number}</span>
    <span class="plan-name">${escapeHtml(room.topic.title)}</span>
    <span class="plan-foot">${foot} ${hung}</span>
  </a></li>`;
}

function shown(room) {
  const { exhibit } = room;
  const maker = [exhibit.origin, exhibit.date].filter(Boolean).map(escapeHtml).join(", ");
  return `<div class="frame">${room.piece ? `<img src="/pieces/${room.piece}.jpg" alt="">` : ""}</div>
    <p><strong>${room.number}. ${escapeHtml(room.topic.title)}</strong>${maker}</p>`;
}

function wing(key, course, width, first) {
  const own = rooms.filter((room) => room.key === key);
  const open = width >= 960;
  const { cells, height, court, courtDoor } = open ? aroundCourt(own, width) : inRows(own, width);
  const doors = cells.slice(1).map((cell, i) => doorBetween(cells[i], cell));
  const entrance = { x: EDGE + 28, y: 0, w: DOOR, h: OUTER + 1 };
  const withPiece = own.filter((room) => room.piece);
  const featured = withPiece[Math.floor(Date.now() / 86400000) % withPiece.length] ?? own[0];
  const heading = `<h2>${escapeHtml(course.name)}</h2><p class="wing-code">${course.code}, ${own.length} salas</p>`;
  return `<section class="wall" data-wing="${key}" id="ala-${key}">
    ${first ? `<div class="wall-title"><h1>Plano del museo</h1></div>` : ""}
    ${open ? "" : `<header class="plan-head">${heading}</header>`}
    <p class="entrance">Entrada</p>
    <div class="building" style="height:${height}px">
      ${open ? `<div class="court" ${box(court, INNER / 2)}>${heading}<div class="court-piece" aria-hidden="true">${shown(featured)}</div></div>` : ""}
      <ol>${cells.map(roomCell).join("")}</ol>
      ${[entrance, ...doors].map((door) => `<i class="doorgap" ${box(door)}></i>`).join("")}
      ${open ? `<i class="doorgap to-court" ${box(courtDoor)}></i>` : ""}
    </div>
  </section>`;
}

function draw() {
  const style = getComputedStyle(wings.querySelector(".wall") ?? wings);
  const width = Math.min(wings.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight), 1360);
  if (Math.abs(width - drawnWidth) < 1) return;
  drawnWidth = width;
  wings.innerHTML = Object.entries(data.courses)
    .map(([key, course], i) => wing(key, course, width, i === 0))
    .join("");
}

function showInCourt(event) {
  const link = event.target.closest(".plan-room");
  const court = link?.closest(".building").querySelector(".court-piece");
  if (!court || court.dataset.number === link.dataset.number) return;
  const key = link.closest(".wall").dataset.wing;
  court.dataset.number = link.dataset.number;
  court.innerHTML = shown(rooms.find((room) => room.key === key && room.number === Number(link.dataset.number)));
}

wings.addEventListener("pointerover", showInCourt);
wings.addEventListener("focusin", showInCourt);

fetchJson("/api/museum")
  .then((museum) => {
    data = museum;
    rooms = museumRooms(museum);
    wings.innerHTML = `<section class="wall"></section>`;
    draw();
    document.getElementById(location.hash.slice(1))?.scrollIntoView();
    new ResizeObserver(() => requestAnimationFrame(draw)).observe(wings);
  })
  .catch((error) => {
    wings.innerHTML = `<div class="page"><p class="message error">${escapeHtml(error.message)}</p></div>`;
  });
