import { escapeHtml, paintingImage, roomLink } from "./common.js";

const SIZES = [1.22, 0.86, 1, 0.8, 1.12, 0.92, 1.3, 0.84, 1.04];

function across(room, turn) {
  const [width, height] = room.painting ?? [16, 9];
  return Math.sqrt(width / height) * SIZES[turn % SIZES.length];
}

function painting(room, size) {
  const note = room.note ? `<span class="painting-note">${escapeHtml(room.note)}</span>` : "";
  const [width, height] = room.painting ?? [16, 9];
  return `<li style="--across: ${size.toFixed(3)}; --ratio: ${(width / height).toFixed(3)}"><a class="painting" href="${roomLink(room)}">
    <span class="frame">${paintingImage(room)}</span>
    <span class="painting-name"><span class="painting-number">${room.number}</span> ${escapeHtml(room.topic.title)}</span>${note}
  </a></li>`;
}

function evenRows(sizes, count) {
  const goal = sizes.reduce((sum, size) => sum + size, 0) / count;
  const best = Array.from({ length: count + 1 }, () => Array(sizes.length + 1).fill(Infinity));
  const cuts = best.map((row) => row.map(() => 0));
  best[0][0] = 0;
  for (let row = 1; row <= count; row += 1) {
    for (let end = 1; end <= sizes.length; end += 1) {
      let width = 0;
      for (let start = end - 1; start >= 0; start -= 1) {
        width += sizes[start];
        const cost = best[row - 1][start] + (width - goal) ** 2;
        if (cost < best[row][end]) {
          best[row][end] = cost;
          cuts[row][end] = start;
        }
      }
    }
  }
  const rows = [];
  for (let row = count, end = sizes.length; row > 0; row -= 1) {
    rows.unshift([cuts[row][end], end]);
    end = cuts[row][end];
  }
  return rows;
}

function rowCount(sizes) {
  const total = sizes.reduce((sum, size) => sum + size, 0);
  const room = Math.min(innerWidth * 0.92, 1360) / 210;
  return Math.min(Math.max(Math.round(total / room), 1), sizes.length);
}

export function salon(rooms) {
  const sizes = rooms.map(across);
  return evenRows(sizes, rowCount(sizes))
    .map(([start, end]) => `<ul class="salon-row">${rooms.slice(start, end).map((room, k) => painting(room, sizes[start + k])).join("")}</ul>`)
    .join("");
}
