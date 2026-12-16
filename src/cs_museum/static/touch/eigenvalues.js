import { AMBER, BLUE, DIM, INK, MUTED, TEAL, write } from "./board.js";

const MATRICES = [
  [[2, 1], [1, 2]],
  [[1, 2], [2, -2]],
  [[2, 1], [0, 2]],
  [[1, -1], [1, 1]],
];
const REACH = 3.35;
const SNAP = 2.2;
const SLICES = 45;
const COLORS = [AMBER, TEAL];

const turn = (degrees) => (degrees * Math.PI) / 180;
const halfTurn = (degrees) => ((degrees % 180) + 180) % 180;

function apply([[a, b], [c, d]], [x, y]) {
  return [a * x + b * y, c * x + d * y];
}

function ownLines([[a, b], [c, d]]) {
  const trace = a + d;
  const inside = trace * trace - 4 * (a * d - b * c);
  if (inside < 0) return [];
  const root = Math.sqrt(inside);
  const values = root ? [(trace + root) / 2, (trace - root) / 2] : [trace / 2];
  return values.map((value) => {
    const [x, y] = b ? [b, value - a] : c ? [value - d, c] : value === a ? [1, 0] : [0, 1];
    return { value, angle: halfTurn((Math.atan2(y, x) * 180) / Math.PI) };
  });
}

function apart(a, b) {
  const gap = Math.abs(halfTurn(a) - halfTurn(b));
  return Math.min(gap, 180 - gap);
}

export function start({ say }) {
  let turnOf = 0;
  let matrix = MATRICES[0];
  let lines = ownLines(matrix);
  let found = new Set();
  let visited = new Set();
  let trail = [];
  let angle = 100;
  let center = [0, 0];
  let unit = 1;
  let size = [0, 0];
  let wide = true;

  const unitVector = () => [Math.cos(turn(angle)), Math.sin(turn(angle))];
  const place = ([x, y]) => [center[0] + unit * x, center[1] - unit * y];
  const match = () => lines.findIndex((line) => apart(line.angle, angle) < 0.01);

  function tell() {
    const all = visited.size === SLICES;
    const here = match();
    if (here >= 0) {
      const value = lines[here].value;
      const what = `Av queda en la misma recta que v: λ = ${value}${value < 0 ? ", y por eso apunta al revés" : ""}.`;
      if (found.size === 2) return say(`${what} Ya encontraste las dos rectas.`);
      if (lines.length === 1 && all) return say(`${what} Diste toda la vuelta y es la única.`);
      return say(`${what} ¿Habrá otra?`);
    }
    if (found.size === 2) return say("Ya encontraste las dos rectas. Prueba con otra matriz.");
    if (all && !lines.length) return say("Diste toda la vuelta y no hay ninguna: esta matriz gira todos los vectores.");
    if (all && found.size === 1 && lines.length === 1) return say("Diste toda la vuelta: esta matriz tiene una sola recta.");
    const [x, y] = apply(matrix, unitVector());
    const gap = Math.round(apart((Math.atan2(y, x) * 180) / Math.PI, angle));
    return say(`Gira v hasta que Av caiga en su misma recta. Están separados ${gap}°.`);
  }

  function aim(next, snap = true) {
    const near = snap ? lines.find((line) => apart(line.angle, next) < SNAP) : null;
    if (near) next = [near.angle, near.angle + 180].reduce((best, option) => {
      const gap = (value) => Math.abs(((value - next + 540) % 360) - 180);
      return gap(option) < gap(best) ? option : best;
    });
    const sweep = ((next - angle + 540) % 360) - 180;
    if (Math.abs(sweep) < 60) {
      const steps = Math.max(1, Math.ceil(Math.abs(sweep)));
      for (let k = 1; k <= steps; k += 1) {
        const passed = angle + (sweep * k) / steps;
        visited.add(Math.floor((halfTurn(passed) / 180) * SLICES) % SLICES);
        trail.push(apply(matrix, [Math.cos(turn(passed)), Math.sin(turn(passed))]));
      }
      if (trail.length > 800) trail = trail.slice(-800);
    } else {
      trail.push(null);
    }
    angle = next;
    const here = match();
    if (here >= 0) found.add(here);
    tell();
  }

  function arrow(pen, tip, color, thick) {
    const [x0, y0] = center;
    const [x1, y1] = place(tip);
    const long = Math.hypot(x1 - x0, y1 - y0);
    if (long < 1) return;
    const head = Math.min(thick * 3.6, long * 0.5);
    const [ux, uy] = [(x1 - x0) / long, (y1 - y0) / long];
    pen.strokeStyle = color;
    pen.fillStyle = color;
    pen.lineWidth = thick;
    pen.beginPath();
    pen.moveTo(x0, y0);
    pen.lineTo(x1 - ux * head * 0.9, y1 - uy * head * 0.9);
    pen.stroke();
    pen.beginPath();
    pen.moveTo(x1, y1);
    pen.lineTo(x1 - ux * head - uy * head * 0.45, y1 - uy * head + ux * head * 0.45);
    pen.lineTo(x1 - ux * head + uy * head * 0.45, y1 - uy * head - ux * head * 0.45);
    pen.fill();
  }

  function tag(pen, text, tip, color, far) {
    const long = Math.hypot(...tip) || 1;
    const [x, y] = place(tip.map((value) => value * (1 + far / (unit * long))));
    write(pen, text, x, y, 21, color, { italic: true, align: "center" });
  }

  function drawMatrix(pen, x, y, letter) {
    write(pen, "A", x, y, letter, INK, { italic: true });
    write(pen, "=", x + letter * 1.05, y, letter);
    const left = x + letter * 2.5;
    const cell = letter * 1.35;
    matrix.forEach((row, r) => row.forEach((value, c) => {
      write(pen, String(value).replace("-", "−"), left + cell * (c + 0.5), y + letter * 1.2 * (r - 0.5), letter, INK, { align: "center" });
    }));
    pen.strokeStyle = INK;
    pen.lineWidth = Math.max(1.5, letter * 0.06);
    const tall = letter * 1.2;
    for (const [edge, bulge] of [[left, -1], [left + cell * 2, 1]]) {
      pen.beginPath();
      pen.moveTo(edge, y - tall);
      pen.quadraticCurveTo(edge + bulge * letter * 0.5, y, edge, y + tall);
      pen.stroke();
    }
  }

  function drawFound(pen, x, y, letter, across) {
    let at = 0;
    lines.forEach((line, k) => {
      if (!found.has(k)) return;
      const text = `λ = ${String(line.value).replace("-", "−")}`;
      write(pen, text, across ? x + at * letter * 3.9 : x, across ? y : y + at * letter * 1.7, letter, COLORS[k]);
      at += 1;
    });
  }

  tell();
  return {
    label: "Un vector v y su imagen Av. Con las flechas izquierda y derecha se gira v.",
    actions: [
      ["Otra matriz", () => {
        turnOf = (turnOf + 1) % MATRICES.length;
        matrix = MATRICES[turnOf];
        lines = ownLines(matrix);
        found = new Set();
        visited = new Set();
        trail = [];
        angle = 100;
        tell();
      }],
    ],
    resize(width, height) {
      size = [width, height];
      wide = width > height;
      const room = wide ? height : Math.min(width, height - 110);
      unit = room / 2 / REACH;
      center = wide ? [width * 0.36, height / 2] : [width / 2, 110 + (height - 110) / 2];
    },
    press(x, y) {
      this.move(x, y);
    },
    move(x, y) {
      if (Math.hypot(x - center[0], y - center[1]) < 8) return;
      aim((Math.atan2(center[1] - y, x - center[0]) * 180) / Math.PI);
    },
    release() {},
    step(dx, dy) {
      const next = angle - (dx || dy) * 2.5;
      const passed = lines.find((line) => apart(line.angle, angle) > 0.01 && apart(line.angle, next) < 2.5);
      aim(next, Boolean(passed));
    },
    draw(pen) {
      const far = REACH * 1.5;
      pen.save();
      pen.beginPath();
      pen.rect(0, wide ? 0 : 96, size[0], size[1]);
      pen.clip();
      pen.strokeStyle = DIM;
      pen.lineWidth = 1;
      for (let k = -8; k <= 8; k += 1) {
        pen.globalAlpha = k ? 0.55 : 1;
        pen.beginPath();
        pen.moveTo(...place([k, -far * 2]));
        pen.lineTo(...place([k, far * 2]));
        pen.moveTo(...place([-far * 2, k]));
        pen.lineTo(...place([far * 2, k]));
        pen.stroke();
      }
      pen.globalAlpha = 1;
      pen.strokeStyle = MUTED;
      pen.beginPath();
      pen.arc(...center, unit, 0, 7);
      pen.stroke();
      lines.forEach((line, k) => {
        if (!found.has(k)) return;
        const way = [Math.cos(turn(line.angle)) * far * 2, Math.sin(turn(line.angle)) * far * 2];
        pen.strokeStyle = COLORS[k];
        pen.lineWidth = 2;
        pen.setLineDash([7, 6]);
        pen.beginPath();
        pen.moveTo(...place(way));
        pen.lineTo(...place(way.map((value) => -value)));
        pen.stroke();
        pen.setLineDash([]);
      });
      pen.strokeStyle = BLUE;
      pen.globalAlpha = 0.6;
      pen.lineWidth = 2;
      pen.beginPath();
      let lifted = true;
      for (const point of trail) {
        if (point && lifted) pen.moveTo(...place(point));
        else if (point) pen.lineTo(...place(point));
        lifted = !point;
      }
      pen.stroke();
      pen.globalAlpha = 1;
      const here = match();
      const v = unitVector();
      const image = apply(matrix, v);
      const color = here >= 0 ? COLORS[here] : BLUE;
      arrow(pen, image, color, 5);
      arrow(pen, v, INK, 5);
      const [x, y] = place(v);
      pen.strokeStyle = INK;
      pen.lineWidth = 1.5;
      pen.beginPath();
      pen.arc(x, y, 15, 0, 7);
      pen.stroke();
      tag(pen, "Av", image, color, 20);
      const aside = here >= 0 ? [v[0] + (-v[1] * 34) / unit, v[1] + (v[0] * 34) / unit] : v;
      tag(pen, "v", aside, INK, here >= 0 ? 0 : 30);
      pen.restore();
      if (wide) {
        const letter = Math.min(size[0] * 0.036, 38);
        drawMatrix(pen, size[0] * 0.74, size[1] * 0.3, letter);
        drawFound(pen, size[0] * 0.74, size[1] * 0.56, letter, false);
      } else {
        drawMatrix(pen, 18, 48, 24);
        drawFound(pen, 160, 48, 20, true);
      }
      return false;
    },
  };
}
