import { AMBER, arrowHead, BLUE, DIM, disk, formula, GREEN, INK, MUTED, segment, TEAL, write } from "./board.js";

const DEEP = "#24466f";
const ROUND = 2 * Math.PI;
const line = (count, spot) => Array.from({ length: count + 1 }, (_, k) => spot(k / count));
const circle = (c) => (c > 0 ? [line(90, (t) => [Math.sqrt(c) * Math.cos(ROUND * t), Math.sqrt(c) * Math.sin(ROUND * t)])] : []);
const slant = (c) => [[[-9, (c + 9) / 2], [9, (c - 9) / 2]]];

function branches(c) {
  if (Math.abs(c) < 0.004) return [[[-9, 0], [9, 0]], [[0, -9], [0, 9]]];
  const arm = line(80, (t) => {
    const x = Math.abs(c) / 9 * (81 / Math.abs(c)) ** t;
    return [x, c / x];
  });
  return [arm, arm.map(([x, y]) => [-x, -y])];
}

const PROBLEMS = [
  {
    goal: "f(x, y) = xy",
    limit: "x² + 4y² = 8",
    rule: (x, y) => x * y,
    climb: (x, y) => [y, x],
    out: (x, y) => [2 * x, 8 * y],
    axes: [Math.sqrt(8), Math.sqrt(2)],
    level: branches,
    levels: [-3, -2, -1, 1, 2, 3],
    stops: [1, 3, 5, 7].map((k) => (k * Math.PI) / 4),
    from: 0.2,
  },
  {
    goal: "f(x, y) = x + 2y",
    limit: "x² + y² = 5",
    rule: (x, y) => x + 2 * y,
    climb: () => [1, 2],
    out: (x, y) => [2 * x, 2 * y],
    axes: [Math.sqrt(5), Math.sqrt(5)],
    level: slant,
    levels: [-7, -5, -3, -1, 1, 3, 5, 7],
    stops: [Math.atan2(2, 1), Math.atan2(2, 1) + Math.PI],
    from: 0.1,
  },
  {
    goal: "f(x, y) = x² + y²",
    limit: "x² + 4y² = 8",
    rule: (x, y) => x * x + y * y,
    climb: (x, y) => [2 * x, 2 * y],
    out: (x, y) => [2 * x, 8 * y],
    axes: [Math.sqrt(8), Math.sqrt(2)],
    level: circle,
    levels: [1, 2, 3.5, 5.5, 8],
    stops: [0, 1, 2, 3].map((k) => (k * Math.PI) / 2),
    from: 0.75,
  },
];

const show = (value) => (Math.abs(value) < 0.005 ? 0 : value).toFixed(2).replace("-", "−");
const turnOf = (t) => ((t % ROUND) + ROUND) % ROUND;
const apart = (a, b) => Math.abs(turnOf(a - b + Math.PI) - Math.PI);

export function start({ say }) {
  let turn = 0;
  let problem = PROBLEMS[0];
  let t = problem.from;
  let found = new Set();
  let seen = new Set();
  let unit = 1;
  let center = [0, 0];
  let size = [0, 0];
  let wide = true;

  const spotAt = (angle) => [problem.axes[0] * Math.cos(angle), problem.axes[1] * Math.sin(angle)];
  const valueAt = (angle) => problem.rule(...spotAt(angle));
  const place = ([x, y]) => [center[0] + unit * x, center[1] - unit * y];
  const stopped = () => problem.stops.findIndex((stop) => apart(stop, t) < 1e-6);

  function tell() {
    const total = problem.stops.length;
    const values = problem.stops.map(valueAt);
    if (stopped() < 0) return say(`Arrastra el punto por la curva verde. Aquí las flechas apuntan distinto, así que f todavía puede ${found.size ? "cambiar" : "subir o bajar"} si te mueves.`);
    if (found.size === total) return say(`Son todos: el valor más alto es ${show(Math.max(...values))} y el más bajo, ${show(Math.min(...values))}. Están donde las dos flechas quedan en la misma recta.`);
    return say(`Las dos flechas quedaron en la misma recta y las dos curvas apenas se tocan. Llevas ${found.size} de ${total} puntos así.`);
  }

  function go(next, snap = 0.045) {
    const gap = turnOf(next - t + Math.PI) - Math.PI;
    const steps = Math.max(1, Math.ceil(Math.abs(gap) / 0.01));
    for (let k = 0; k <= steps; k += 1) seen.add(Math.round((turnOf(t + (gap * k) / steps) / ROUND) * 360) % 360);
    const stop = problem.stops.findIndex((angle) => apart(angle, next) < snap);
    t = stop < 0 ? turnOf(next) : turnOf(problem.stops[stop]);
    if (stop >= 0) found.add(stop);
    tell();
  }

  function choose(next) {
    problem = next;
    t = problem.from;
    found = new Set();
    seen = new Set();
    tell();
  }

  const aim = (x, y) => go(Math.atan2((center[1] - y) / problem.axes[1], (x - center[0]) / problem.axes[0]));

  function curve(pen, points, color, thick) {
    pen.strokeStyle = color;
    pen.lineWidth = thick;
    pen.beginPath();
    for (const point of points) pen.lineTo(...place(point));
    pen.stroke();
  }

  function arrow(pen, from, [vx, vy], long, color, thick) {
    const size = Math.hypot(vx, vy);
    const way = [vx / size, -vy / size];
    const start = place(from);
    const tip = [start[0] + way[0] * long, start[1] + way[1] * long];
    segment(pen, start, [tip[0] - way[0] * 10, tip[1] - way[1] * 10], color, thick);
    arrowHead(pen, tip, way, 15, color);
  }

  function ribbon(pen, [x, y, width, height]) {
    const values = problem.stops.map(valueAt);
    const low = Math.min(...values);
    const high = Math.max(...values);
    const at = (angle) => [x + (turnOf(angle) / ROUND) * width, y + height - ((valueAt(angle) - low) / (high - low)) * height];
    segment(pen, [x, y + height + 12], [x + width, y + height + 12], DIM, 1.5);
    pen.strokeStyle = AMBER;
    pen.lineWidth = 2.5;
    pen.beginPath();
    for (let k = 0; k < 360; k += 1) {
      if (!seen.has(k)) continue;
      const angle = (k / 360) * ROUND;
      if (seen.has(k - 1)) pen.lineTo(...at(angle));
      else pen.moveTo(...at(angle));
    }
    pen.stroke();
    for (const k of found) disk(pen, at(problem.stops[k]), 5, GREEN);
    disk(pen, at(t), 6, INK);
  }

  tell();
  return {
    label: "Una curva cerrada, las curvas de nivel de una función y sus dos gradientes. Las flechas del teclado mueven el punto por la curva.",
    actions: [
      ["Otra función", () => {
        turn = (turn + 1) % PROBLEMS.length;
        choose(PROBLEMS[turn]);
      }],
      ["Empezar otra vez", () => choose(problem)],
    ],
    resize(width, height) {
      size = [width, height];
      wide = width > height;
      unit = wide ? Math.min((width * 0.62) / 7.4, height / 6.4) : width / 8.4;
      center = wide ? [width * 0.32, height / 2] : [width / 2, 84 + (height - 230) / 2];
    },
    press: aim,
    move: aim,
    release() {},
    step(dx, dy) {
      go(t + (dx > 0 || dy > 0 ? -0.06 : 0.06), 0.031);
    },
    draw(pen) {
      const here = spotAt(t);
      const value = valueAt(t);
      const done = stopped() >= 0;
      const box = wide ? [0, 0, size[0] * 0.64, size[1]] : [0, 76, size[0], size[1] - 222];
      pen.save();
      pen.beginPath();
      pen.rect(...box);
      pen.clip();
      segment(pen, place([-9, 0]), place([9, 0]), DIM, 1.5);
      segment(pen, place([0, -9]), place([0, 9]), DIM, 1.5);
      for (const c of problem.levels) for (const part of problem.level(c)) curve(pen, part, DEEP, 1.5);
      for (const part of problem.level(value)) curve(pen, part, AMBER, 3);
      curve(pen, line(120, (k) => spotAt(k * ROUND)), TEAL, 4);
      for (const k of found) disk(pen, place(spotAt(problem.stops[k])), 6, GREEN);
      pen.restore();
      const long = unit * 1.3;
      arrow(pen, here, problem.out(...here), long, done ? GREEN : TEAL, 4);
      arrow(pen, here, problem.climb(...here), long * 0.62, BLUE, 5);
      disk(pen, place(here), 10, INK, done ? GREEN : "#000", 3);

      const [fx, fy] = problem.climb(...here);
      const [gx, gy] = problem.out(...here);
      const law = `∇f = ${show((fx * gx + fy * gy) / (gx * gx + gy * gy))} ∇g`;
      if (wide) {
        const letter = Math.min(27, size[0] * 0.031);
        const x = size[0] * 0.68;
        formula(pen, problem.goal, x, size[1] * 0.13, letter, BLUE);
        formula(pen, problem.limit, x, size[1] * 0.22, letter, TEAL);
        let along = x;
        for (const part of ["valor de ", "f", " en el punto"]) {
          write(pen, part, along, size[1] * 0.35, letter * 0.75, MUTED, { italic: part === "f" });
          along += pen.measureText(part).width;
        }
        write(pen, show(value), x, size[1] * 0.45, letter * 1.7, AMBER);
        if (done) formula(pen, law, x, size[1] * 0.58, letter, GREEN);
        ribbon(pen, [x, size[1] * 0.7, size[0] * 0.27, size[1] * 0.18]);
      } else {
        formula(pen, problem.goal, 18, 28, 20, BLUE);
        formula(pen, problem.limit, size[0] - 18, 28, 20, TEAL, "right");
        formula(pen, `f = ${show(value)}`, 18, 60, 22, AMBER);
        if (done) formula(pen, law, size[0] - 18, 60, 20, GREEN, "right");
        ribbon(pen, [20, size[1] - 122, size[0] - 40, 84]);
      }
      return false;
    },
  };
}
