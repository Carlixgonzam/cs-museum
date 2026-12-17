import { AMBER, BLUE, disk, GREEN, INK, MUTED, near, ORANGE, RED, segment, TEAL, write } from "./board.js";

const WIDEST = 60;
const TALLEST = 36;
const COLORS = [BLUE, TEAL, ORANGE, GREEN, RED];

function divide(a, b) {
  let [x, y, w, h] = [0, 0, a, b];
  let side = w >= h ? 0 : 1;
  const steps = [];
  while (w && h) {
    const small = Math.min(w, h);
    const big = Math.max(w, h);
    const times = Math.floor(big / small);
    const left = big % small;
    const squares = Array.from({ length: times }, (_, i) => [
      [x + i * small, y],
      [x, y + h - (i + 1) * small],
      [x + w - (i + 1) * small, y],
      [x, y + i * small],
    ][side]);
    steps.push({ big, times, small, left, squares, side });
    if (side === 0) x += times * small;
    if (side === 3) y += times * small;
    if (side % 2) h = left;
    else w = left;
    side = (side + 1) % 4;
  }
  return steps;
}

function longest() {
  let best = { count: 0 };
  for (let a = 1; a <= WIDEST; a += 1) {
    for (let b = 1; b <= Math.min(a, TALLEST); b += 1) {
      const count = divide(a, b).length;
      if (count > best.count) best = { a, b, count };
    }
  }
  return best;
}

export function start({ say }) {
  const record = longest();
  let a = 52;
  let b = 20;
  let steps = divide(a, b);
  let offset = [0, 0];
  let held = false;
  let unit = 1;
  let corner = [0, 0];
  let size = [0, 0];
  let wide = true;

  const place = (x, y) => [corner[0] + unit * x, corner[1] - unit * y];
  const common = () => steps.at(-1).small;

  function tell() {
    const count = steps.length;
    const fact = `mcd(${a}, ${b}) = ${common()}, en ${count} ${count === 1 ? "división" : "divisiones"}.`;
    if (count === record.count) return say(`${fact} Lo lograste: aquí no hay un par más largo. Son dos números de Fibonacci seguidos, y por eso sale la espiral.`);
    if (common() === 1) return say(`${fact} No comparten ningún divisor mayor que 1. Reto: busca el par que pide más divisiones.`);
    return say(`${fact} El cuadrado amarillo cabe exacto en los dos lados. Arrastra la esquina para cambiar los números.`);
  }

  function set(x, y) {
    a = Math.max(1, Math.min(WIDEST, Math.round(x)));
    b = Math.max(1, Math.min(TALLEST, Math.round(y)));
    steps = divide(a, b);
    tell();
  }

  function spiral(pen) {
    if (steps.length < 5 || steps.slice(0, -1).some(({ times }) => times > 1)) return;
    pen.strokeStyle = INK;
    pen.lineWidth = 2.5;
    for (const { small, squares, side } of steps) {
      const [x, y] = squares[0];
      const [cx, cy] = place(x + (side === 0 || side === 3 ? small : 0), y + (side > 1 ? small : 0));
      const from = Math.PI * (1 + side / 2);
      pen.beginPath();
      pen.arc(cx, cy, unit * small, from, from + Math.PI / 2);
      pen.stroke();
    }
  }

  tell();
  return {
    label: "Un rectángulo cortado en cuadrados con el algoritmo de Euclides. Las flechas del teclado cambian los dos lados.",
    actions: [
      ["Al azar", () => set(10 + Math.random() * (WIDEST - 10), 6 + Math.random() * (TALLEST - 6))],
      ["Ver el par más largo", () => set(record.a, record.b)],
    ],
    resize(width, height) {
      size = [width, height];
      wide = width > height;
      unit = wide ? Math.min((width * 0.6) / WIDEST, (height - 130) / TALLEST) : (width - 58) / WIDEST;
      corner = wide ? [width * 0.055, height - 52] : [36, 62 + unit * TALLEST];
    },
    press(x, y) {
      const grip = place(a, b);
      held = true;
      offset = near([x, y], grip) < 34 ? [grip[0] - x, grip[1] - y] : [0, 0];
      this.move(x, y);
    },
    move(x, y) {
      if (held) set((x + offset[0] - corner[0]) / unit, (corner[1] - y - offset[1]) / unit);
    },
    release() {
      held = false;
    },
    step(dx, dy) {
      set(a + dx, b - dy);
    },
    draw(pen) {
      const last = steps.length - 1;
      const shade = (k) => (k === last ? AMBER : COLORS[k % COLORS.length]);
      steps.forEach(({ small, squares }, k) => {
        pen.fillStyle = shade(k);
        for (const [x, y] of squares) {
          const [px, py] = place(x, y + small);
          const gap = Math.min(1.5, (unit * small) / 8);
          pen.fillRect(px + gap, py + gap, unit * small - 2 * gap, unit * small - 2 * gap);
        }
      });
      const g = common();
      if (unit * g >= 9) {
        pen.globalAlpha = 0.28;
        for (let x = g; x < a; x += g) segment(pen, place(x, 0), place(x, b), INK, 1);
        for (let y = g; y < b; y += g) segment(pen, place(0, y), place(a, y), INK, 1);
        pen.globalAlpha = 1;
      }
      spiral(pen);
      const [left, top] = place(0, b);
      pen.strokeStyle = INK;
      pen.lineWidth = 2;
      pen.strokeRect(left, top, unit * a, unit * b);
      const letter = wide ? Math.min(26, size[0] * 0.03) : 20;
      write(pen, String(a), left + (unit * a) / 2, corner[1] + letter, letter, MUTED, { align: "center" });
      write(pen, String(b), left - 10, top + (unit * b) / 2, letter, MUTED, { align: "right" });
      disk(pen, place(a, b), 10, INK, "#000", 3);

      const title = wide ? letter * 1.25 : 23;
      const listX = wide ? size[0] * 0.755 : size[0] * 0.34;
      const listY = wide ? size[1] * 0.24 : corner[1] + 66;
      const row = wide ? Math.min(letter * 1.75, (size[1] * 0.7) / record.count) : Math.min(34, (size[1] - listY - 8) / record.count);
      const text = Math.min(letter * 1.05, row * 0.8);
      write(pen, `mcd(${a}, ${b}) = ${g}`, wide ? listX - text * 1.3 : 18, wide ? size[1] * 0.11 : 30, title, INK);
      steps.forEach(({ big, times, small, left: rest }, k) => {
        const y = listY + k * row;
        write(pen, String(big), listX, y, text, INK, { align: "right" });
        let x = listX + text * 0.35;
        for (const [part, color] of [[`= ${times} · `, INK], [String(small), shade(k)], [` + ${rest}`, INK]]) {
          write(pen, part, x, y, text, color);
          x += pen.measureText(part).width;
        }
      });
      return false;
    },
  };
}
