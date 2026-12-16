import { wantsStillness } from "../common.js";
import { AMBER, BLUE, INK, MUTED, ORANGE, RED, write } from "./board.js";

const WIDE = { columns: 20, rows: 7, start: [4, 3], goal: [16, 3], bend: 10 };
const TALL = { columns: 12, rows: 8, start: [1, 3], goal: [10, 3], bend: 6 };
const SPREAD = 900;

function before(a, b) {
  for (let k = 0; k < 3; k += 1) if (a[k] !== b[k]) return a[k] < b[k];
  return false;
}

function search(map, walls, start, goal, informed) {
  const { columns, rows } = map;
  const name = ([x, y]) => y * columns + x;
  const guess = ([x, y]) => (informed ? Math.abs(x - goal[0]) + Math.abs(y - goal[1]) : 0);
  const cost = new Map([[name(start), 0]]);
  const parent = new Map();
  const opened = [];
  const seen = new Set();
  const queue = [[guess(start), 0, 0, start]];
  let turn = 0;
  while (queue.length) {
    let best = 0;
    for (let k = 1; k < queue.length; k += 1) if (before(queue[k], queue[best])) best = k;
    const cell = queue.splice(best, 1)[0][3];
    const here = name(cell);
    if (seen.has(here)) continue;
    seen.add(here);
    opened.push(cell);
    if (here === name(goal)) break;
    for (const [dx, dy] of [[1, 0], [0, -1], [0, 1], [-1, 0]]) {
      const near = [cell[0] + dx, cell[1] + dy];
      const inside = near[0] >= 0 && near[0] < columns && near[1] >= 0 && near[1] < rows;
      if (!inside || walls.has(name(near))) continue;
      const price = cost.get(here) + 1;
      if (price >= (cost.get(name(near)) ?? Infinity)) continue;
      cost.set(name(near), price);
      parent.set(name(near), cell);
      turn += 1;
      queue.push([price + guess(near), -price, turn, near]);
    }
  }
  if (!seen.has(name(goal))) return { opened, path: null };
  const path = [goal];
  while (name(path[0]) !== name(start)) path.unshift(parent.get(name(path[0])));
  return { opened, path };
}

export function start({ redraw, say }) {
  let map = null;
  let walls = new Set();
  let ends = null;
  let boards = [];
  let runs = [];
  let side = 0;
  let held = null;
  let last = null;
  let began = -Infinity;
  let touched = false;

  const name = ([x, y]) => y * map.columns + x;
  const same = (a, b) => a[0] === b[0] && a[1] === b[1];

  function tell() {
    const [blind, informed] = runs;
    if (!blind.path) return say("No hay camino: las paredes lo cierran. Por eso los dos abrieron todo lo que podían.");
    const steps = blind.path.length - 1;
    const counts = `A* abrió ${informed.opened.length} casillas y costo uniforme, ${blind.opened.length}.`;
    if (!touched) return say(`${counts} Dibuja paredes con el dedo o el mouse, y arrastra los dos puntos.`);
    if (steps >= 12 && informed.opened.length >= blind.opened.length * 0.85) return say(`${counts} Lo lograste: con esas paredes la pista ya casi no ayuda.`);
    return say(`${counts} ¿Puedes dibujar unas paredes con las que la pista no le sirva a A*?`);
  }

  function solve() {
    runs = [false, true].map((informed) => search(map, walls, ends.start, ends.goal, informed));
    tell();
  }

  function spread() {
    began = wantsStillness() ? -Infinity : performance.now();
    redraw();
  }

  function begin() {
    const middle = map.start[1];
    ends = { start: [...map.start], goal: [...map.goal] };
    walls = new Set();
    for (let y = middle - 2; y <= middle + 2; y += 1) walls.add(name([map.bend, y]));
    for (const y of [middle - 2, middle + 2]) for (const x of [map.bend - 2, map.bend - 1]) walls.add(name([x, y]));
    touched = false;
    solve();
    spread();
  }

  function cellOn({ left, top }, x, y) {
    return [Math.floor((x - left) / side), Math.floor((y - top) / side)];
  }

  function inside([x, y]) {
    return x >= 0 && x < map.columns && y >= 0 && y < map.rows;
  }

  function paintWall(cell) {
    if (same(cell, ends.start) || same(cell, ends.goal)) return;
    if (held.erase) walls.delete(name(cell));
    else walls.add(name(cell));
  }

  function carry(end, cell) {
    const other = end === "start" ? ends.goal : ends.start;
    if (same(cell, other) || walls.has(name(cell))) return;
    ends[end] = cell;
  }

  function drawBoard(pen, { left, top }, run, color, share) {
    const shown = run.opened.slice(0, Math.ceil(run.opened.length * share));
    pen.fillStyle = color;
    pen.globalAlpha = 0.55;
    for (const [x, y] of shown) pen.fillRect(left + x * side + 1, top + y * side + 1, side - 2, side - 2);
    pen.globalAlpha = 1;
    pen.fillStyle = MUTED;
    for (const wall of walls) pen.fillRect(left + (wall % map.columns) * side, top + Math.floor(wall / map.columns) * side, side + 0.5, side + 0.5);
    pen.strokeStyle = MUTED;
    pen.lineWidth = 1.5;
    pen.strokeRect(left, top, side * map.columns, side * map.rows);
    const middle = ([x, y]) => [left + (x + 0.5) * side, top + (y + 0.5) * side];
    if (run.path && share === 1) {
      pen.strokeStyle = AMBER;
      pen.lineWidth = Math.max(3, side * 0.13);
      pen.lineJoin = "miter";
      pen.beginPath();
      run.path.forEach((cell, k) => (k ? pen.lineTo(...middle(cell)) : pen.moveTo(...middle(cell))));
      pen.stroke();
    }
    for (const [cell, shade] of [[ends.start, INK], [ends.goal, RED]]) {
      pen.fillStyle = shade;
      pen.beginPath();
      pen.arc(...middle(cell), side * 0.34, 0, 7);
      pen.fill();
    }
  }

  return {
    label: "Dos mapas iguales: en uno busca costo uniforme y en el otro A*. Con las flechas se mueve la meta.",
    actions: [
      ["Borrar paredes", () => {
        walls.clear();
        touched = true;
        solve();
        spread();
      }],
    ],
    resize(width, height) {
      const next = width > height ? WIDE : TALL;
      const wide = next === WIDE;
      const label = wide ? 0 : 30;
      const edge = wide ? height * 0.05 : 14;
      side = Math.floor(Math.min(wide ? width * 0.7 / next.columns : (width - 2 * edge) / next.columns, (height - edge * 3 - label * 2) / (2 * next.rows)));
      const left = wide ? edge : (width - side * next.columns) / 2;
      const gap = (height - 2 * side * next.rows - 2 * label) / 3;
      boards = [0, 1].map((k) => ({ left, top: gap + label + k * (side * next.rows + gap + label) }));
      boards.wide = wide;
      boards.text = left + side * next.columns + width * 0.03;
      boards.size = wide ? Math.max(15, width * 0.023) : 17;
      if (next === map) return;
      map = next;
      held = null;
      begin();
    },
    press(x, y) {
      const board = boards.findIndex((place) => inside(cellOn(place, x, y)));
      if (board < 0) return;
      const cell = cellOn(boards[board], x, y);
      touched = true;
      last = cell;
      if (same(cell, ends.start)) held = { board, end: "start" };
      else if (same(cell, ends.goal)) held = { board, end: "goal" };
      else held = { board, erase: walls.has(name(cell)) };
      if (!held.end) paintWall(cell);
      began = -Infinity;
      solve();
    },
    move(x, y) {
      if (!held) {
        this.press(x, y);
        return;
      }
      const most = [map.columns, map.rows];
      const cell = cellOn(boards[held.board], x, y).map((value, axis) => Math.min(Math.max(value, 0), most[axis] - 1));
      if (same(cell, last)) return;
      const stretch = Math.max(Math.abs(cell[0] - last[0]), Math.abs(cell[1] - last[1]));
      for (let k = 1; k <= stretch; k += 1) {
        const between = [0, 1].map((axis) => Math.round(last[axis] + ((cell[axis] - last[axis]) * k) / stretch));
        if (held.end) carry(held.end, between);
        else paintWall(between);
      }
      last = cell;
      solve();
    },
    release() {
      if (!held) return;
      held = null;
      spread();
    },
    step(dx, dy) {
      const cell = [ends.goal[0] + dx, ends.goal[1] + dy];
      if (!inside(cell)) return;
      touched = true;
      carry("goal", cell);
      solve();
    },
    draw(pen, now) {
      const share = Math.min((now - began) / SPREAD, 1);
      const most = runs[0].opened.length;
      [BLUE, ORANGE].forEach((color, k) => {
        const own = Math.min((share * most) / Math.max(runs[k].opened.length, 1), 1);
        const count = Math.ceil(runs[k].opened.length * own);
        const title = k ? "A*" : "costo uniforme";
        drawBoard(pen, boards[k], runs[k], color, own);
        const { top, left } = boards[k];
        if (boards.wide) {
          const middle = top + (side * map.rows) / 2;
          write(pen, title, boards.text, middle - boards.size * 1.9, boards.size * 1.05, color);
          write(pen, String(count), boards.text, middle, boards.size * 2.5, INK);
          write(pen, "casillas abiertas", boards.text, middle + boards.size * 1.9, boards.size * 0.95, MUTED);
        } else {
          write(pen, title, left, top - 16, boards.size, color);
          write(pen, `${count} casillas`, left + side * map.columns, top - 16, boards.size, INK, { align: "right" });
        }
      });
      return share < 1;
    },
  };
}
