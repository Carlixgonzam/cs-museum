import { wantsStillness } from "../common.js";
import { AMBER, arrowHead, BLUE, disk, GREEN, INK, MUTED, near, ORANGE, RED, segment, write } from "./board.js";

const FIRST = { next: [[0, 1], [2, 0], [1, 2]], accepts: [true, false, false] };
const NUMBERS = 24;
const SHADES = [BLUE, ORANGE];
const WALK = 420;

const copy = ({ next, accepts }) => ({ next: next.map((row) => [...row]), accepts: [...accepts] });
const reach = (machine, word) => [...word].reduce((state, bit) => machine.next[state][bit], 0);
const takes = (machine, number) => machine.accepts[reach(machine, number.toString(2))];
const isExactly = (machine, rule) => Array.from({ length: 128 }, (_, number) => number).every((number) => takes(machine, number) === rule(number));

export function start({ say, redraw }) {
  let machine = copy(FIRST);
  let word = "1001";
  let homes = [];
  let radius = 34;
  let tape = { left: 0, top: 0, side: 40, most: 8 };
  let grid = { left: 0, top: 0, across: 6, side: 40, tall: 40 };
  let wide = true;
  let held = null;
  let walk = null;
  const solved = new Set();

  function tell() {
    const number = word ? parseInt(word, 2) : null;
    const good = machine.accepts[reach(machine, word)];
    const verdict = word ? `${word} es ${number} en binario y se ${good ? "acepta" : "rechaza"}.` : "Escribe una palabra con las casillas 0 y 1.";
    if (isExactly(machine, (n) => n % 3 === 0)) return say(`${verdict} Esta máquina acepta los múltiplos de 3. Arrastra un 0 o un 1 hasta otro estado para cambiarla.`);
    if (isExactly(machine, (n) => n % 2 === 0)) solved.add("pares");
    if (isExactly(machine, (n) => n % 4 === 0)) solved.add("cuartos");
    if (isExactly(machine, (n) => n % 2 === 0)) return say(`Lo lograste: acepta solo los pares. ${solved.has("cuartos") ? "Ya hiciste los dos retos." : "Ahora intenta que acepte solo los múltiplos de 4."}`);
    if (isExactly(machine, (n) => n % 4 === 0)) return say("Lo lograste: acepta solo los múltiplos de 4, y le bastan tres estados.");
    return say(`${verdict} Reto: cambia las flechas y los estados dobles hasta que acepte solo los ${solved.has("pares") ? "múltiplos de 4" : "pares"}.`);
  }

  function arc(from, to, symbol) {
    const a = homes[from];
    const b = homes[to];
    const twin = machine.next[from][1 - symbol] === to;
    if (from === to) {
      const heart = [0, 1].map((axis) => homes.reduce((sum, home) => sum + home[axis], 0) / 3);
      const out = Math.atan2(a[1] - heart[1], a[0] - heart[0]) + (twin ? (symbol ? 0.62 : -0.62) : 0);
      const center = [a[0] + Math.cos(out) * radius * 1.45, a[1] + Math.sin(out) * radius * 1.45];
      return { loop: true, center, out, label: [a[0] + Math.cos(out) * radius * 2.15, a[1] + Math.sin(out) * radius * 2.15] };
    }
    const long = near(a, b);
    const side = [(b[1] - a[1]) / long, -(b[0] - a[0]) / long];
    const bend = long * (twin ? (symbol ? 0.5 : 0.17) : 0.27);
    const pull = [(a[0] + b[0]) / 2 + side[0] * bend, (a[1] + b[1]) / 2 + side[1] * bend];
    return { a, b, pull, label: [0.5, 0.5].map((_, axis) => a[axis] * 0.25 + pull[axis] * 0.5 + b[axis] * 0.25) };
  }

  function along(shape, t) {
    if (shape.loop) {
      const angle = shape.out + Math.PI + t * 2 * Math.PI;
      return [shape.center[0] + Math.cos(angle) * radius * 0.7, shape.center[1] + Math.sin(angle) * radius * 0.7];
    }
    return [0, 1].map((axis) => shape.a[axis] * (1 - t) ** 2 + 2 * shape.pull[axis] * t * (1 - t) + shape.b[axis] * t * t);
  }

  function drawArrow(pen, from, symbol) {
    const color = SHADES[symbol];
    const moving = held?.from === from && held.symbol === symbol;
    if (moving) {
      const home = homes[from];
      const long = near(home, held.at) || 1;
      const way = [(held.at[0] - home[0]) / long, (held.at[1] - home[1]) / long];
      if (long > radius) segment(pen, [home[0] + way[0] * radius, home[1] + way[1] * radius], held.at, color, 3, [6, 5]);
      disk(pen, held.at, 15, color);
      write(pen, String(symbol), held.at[0], held.at[1] + 1, 20, INK, { align: "center" });
      return;
    }
    const shape = arc(from, machine.next[from][symbol], symbol);
    const home = homes[from];
    const goal = homes[machine.next[from][symbol]];
    pen.strokeStyle = color;
    pen.lineWidth = 3;
    pen.beginPath();
    let tip = null;
    let before = null;
    let begun = false;
    for (let k = 0; k <= 80; k += 1) {
      const point = along(shape, k / 80);
      const outside = near(point, home) > radius + 1 && near(point, goal) > radius + 5;
      if (outside) {
        if (begun) pen.lineTo(...point);
        else pen.moveTo(...point);
        begun = true;
        before = tip;
        tip = point;
      } else if (begun) break;
    }
    pen.stroke();
    if (tip && before) {
      const long = near(tip, before) || 1;
      const way = [(tip[0] - before[0]) / long, (tip[1] - before[1]) / long];
      arrowHead(pen, [tip[0] + way[0] * 5, tip[1] + way[1] * 5], way, 14, color);
    }
    disk(pen, shape.label, 14, "#000", color, 2);
    write(pen, String(symbol), shape.label[0], shape.label[1] + 1, 19, INK, { align: "center" });
  }

  function spell(next, animate = true) {
    const grown = animate && next.length === word.length + 1 && next.startsWith(word);
    if (grown && !wantsStillness()) walk = { from: reach(machine, word), symbol: Number(next.at(-1)), began: performance.now() };
    else walk = null;
    word = next;
    tell();
    redraw();
  }

  function add(bit) {
    if (word.length < tape.most) spell(word + bit);
  }

  return {
    label: "Un autómata de tres estados. Con las teclas 0 y 1 se escribe la palabra y con retroceso se borra.",
    actions: [
      ["Borrar la palabra", () => spell("", false)],
      ["Máquina original", () => {
        machine = copy(FIRST);
        spell("1001", false);
      }],
    ],
    resize(width, height) {
      wide = width > height;
      if (wide) {
        const middle = width * 0.31;
        radius = height * 0.066;
        homes = [[middle - width * 0.17, height * 0.47], [middle + width * 0.17, height * 0.47], [middle, height * 0.79]];
        tape = { left: width * 0.045, top: height * 0.06, side: Math.min(44, width * 0.048), most: 8 };
        const side = Math.min(width * 0.053, 54);
        grid = { left: width * 0.65, top: height * 0.3, across: 6, side, tall: side * 0.94 };
      } else {
        radius = Math.min(27, width * 0.08);
        homes = [[width * 0.24, 190], [width * 0.76, 190], [width * 0.5, 320]];
        const side = (width - 28) / 8;
        tape = { left: 14, top: 16, side, most: 6 };
        grid = { left: 14, top: height - 30 - side * 2.4, across: 8, side, tall: side * 0.8 };
        const room = grid.top - 100;
        homes = [[width * 0.25, 100 + room * 0.3], [width * 0.75, 100 + room * 0.3], [width * 0.5, 100 + room * 0.68]];
      }
      word = word.slice(0, tape.most);
      tell();
    },
    press(x, y) {
      const { left, top, side } = tape;
      if (y > top - 6 && y < top + side + 6 && x >= left) {
        const cell = Math.floor((x - left) / side);
        if (cell < word.length) return spell(word.slice(0, cell), false);
        const offer = Math.floor((x - left - word.length * side - side * 0.25) / side);
        if (word.length < tape.most && (offer === 0 || offer === 1)) add(String(offer));
        return undefined;
      }
      const column = Math.floor((x - grid.left) / grid.side);
      const row = Math.floor((y - grid.top) / grid.tall);
      const number = row * grid.across + column;
      if (column >= 0 && column < grid.across && row >= 0 && number < NUMBERS) return spell(number.toString(2), false);
      let best = null;
      for (let from = 0; from < 3; from += 1) {
        for (const symbol of [0, 1]) {
          const gap = near(arc(from, machine.next[from][symbol], symbol).label, [x, y]);
          if (gap < 26 && (!best || gap < best.gap)) best = { from, symbol, gap, at: [x, y] };
        }
      }
      if (best) {
        held = best;
        walk = null;
        return undefined;
      }
      const state = homes.findIndex((home) => near(home, [x, y]) < radius + 6);
      if (state >= 0) {
        machine.accepts[state] = !machine.accepts[state];
        tell();
      }
      return undefined;
    },
    move(x, y) {
      if (held) held.at = [x, y];
    },
    release() {
      if (!held) return;
      const gaps = homes.map((home) => near(home, held.at));
      const state = gaps.indexOf(Math.min(...gaps));
      if (gaps[state] < radius * 2.2 && near(held.at, arc(held.from, machine.next[held.from][held.symbol], held.symbol).label) > 16) {
        machine.next[held.from][held.symbol] = state;
      }
      held = null;
      tell();
    },
    step(dx) {
      if (dx < 0) spell(word.slice(0, -1), false);
    },
    type(key) {
      if (key === "0" || key === "1") add(key);
      else if (key === "Backspace") spell(word.slice(0, -1), false);
      else return false;
      return true;
    },
    draw(pen, now) {
      const share = walk ? Math.min((now - walk.began) / WALK, 1) : 1;
      const here = reach(machine, word);
      const good = machine.accepts[here];
      const { left, top, side } = tape;
      [...word].forEach((bit, k) => {
        pen.strokeStyle = MUTED;
        pen.lineWidth = 2;
        pen.strokeRect(left + k * side, top, side, side);
        write(pen, bit, left + (k + 0.5) * side, top + side / 2 + 1, side * 0.6, INK, { align: "center" });
      });
      if (word.length < tape.most) {
        for (const bit of [0, 1]) {
          const x = left + word.length * side + side * 0.25 + bit * side;
          pen.fillStyle = SHADES[bit];
          pen.fillRect(x + 3, top + 3, side - 6, side - 6);
          write(pen, String(bit), x + side / 2, top + side / 2 + 1, side * 0.6, INK, { align: "center" });
        }
      }
      const home = homes[0];
      segment(pen, [home[0] - radius * 2.1, home[1] + radius * 1.5], [home[0] - radius * 1.05, home[1] + radius * 0.75], MUTED, 3);
      arrowHead(pen, [home[0] - radius * 0.9, home[1] + radius * 0.64], [0.82, -0.57], 13, MUTED);
      for (let from = 0; from < 3; from += 1) for (const symbol of [0, 1]) drawArrow(pen, from, symbol);
      homes.forEach((spot, state) => {
        const lit = share === 1 && state === here;
        const color = lit && word ? (good ? GREEN : RED) : INK;
        disk(pen, spot, radius, lit ? "#5b5127" : "#000", color, lit ? 4 : 3);
        if (machine.accepts[state]) {
          pen.beginPath();
          pen.arc(...spot, radius - 6, 0, 7);
          pen.lineWidth = 2;
          pen.stroke();
        }
        write(pen, "q", spot[0] - radius * 0.14, spot[1], radius * 0.82, INK, { italic: true, align: "center" });
        write(pen, String(state), spot[0] + radius * 0.24, spot[1] + radius * 0.22, radius * 0.5, INK, { align: "center" });
      });
      if (share < 1) disk(pen, along(arc(walk.from, machine.next[walk.from][walk.symbol], walk.symbol), share), 9, AMBER);
      const letter = wide ? grid.side * 0.42 : grid.side * 0.45;
      write(pen, "los que acepta", grid.left, grid.top - letter * 1.3, letter * 1.05, GREEN);
      for (let number = 0; number < NUMBERS; number += 1) {
        const x = grid.left + (number % grid.across) * grid.side;
        const y = grid.top + Math.floor(number / grid.across) * grid.tall;
        const taken = takes(machine, number);
        if (taken) {
          pen.fillStyle = "#1d4a35";
          pen.fillRect(x + 1.5, y + 1.5, grid.side - 3, grid.tall - 3);
        }
        if (word && number === parseInt(word, 2)) {
          pen.strokeStyle = AMBER;
          pen.lineWidth = 2;
          pen.strokeRect(x + 1.5, y + 1.5, grid.side - 3, grid.tall - 3);
        }
        write(pen, String(number), x + grid.side / 2, y + grid.tall / 2 + 1, letter, taken ? INK : MUTED, { align: "center" });
      }
      return share < 1;
    },
  };
}
