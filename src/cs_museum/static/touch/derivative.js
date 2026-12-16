import { AMBER, BLUE, DIM, formula, GREEN, graph, INK, RED, segment, disk, write } from "./board.js";

const CURVES = [
  { name: "f(x) = x²", rule: (x) => x * x, slope: (x) => 2 * x, answer: "f′(x) = 2x", a: 1, h: 0.75 },
  { name: "f(x) = sin x", rule: Math.sin, slope: Math.cos, answer: "f′(x) = cos x", a: -1, h: 1.6 },
  { name: "f(x) = |x|", rule: Math.abs, slope: (x) => Math.sign(x), answer: "", a: 0, h: 1.4, corner: true },
];
const EDGE = 3.1;
const CLOSE = 0.07;

const round = (value, places = 2) => (Math.abs(value) < 0.5 * 10 ** -places ? 0 : value).toFixed(places);

export function start({ say }) {
  let turn = 0;
  let curve = CURVES[0];
  let { a, h } = curve;
  let trail = [];
  let sides = new Set();
  let held = null;
  let unit = 1;
  let center = [0, 0];
  let size = [0, 0];
  let wide = true;

  const place = (x, y) => [center[0] + unit * x, center[1] - unit * y];
  const atCorner = () => curve.corner && a === 0;
  const tilt = () => {
    if (h) return (curve.rule(a + h) - curve.rule(a)) / h;
    return atCorner() ? held?.side ?? 1 : curve.slope(a);
  };

  function tell() {
    if (atCorner() && sides.size === 2) return say("Por la derecha la pendiente es 1 y por la izquierda, −1. No llegan al mismo número: en la esquina no hay derivada.");
    if (atCorner() && sides.size === 1 && Math.abs(h) < 0.5) return say(`Por ${sides.has(1) ? "la derecha" : "la izquierda"} la pendiente es ${sides.has(1) ? "1" : "−1"}. Ahora pasa el punto verde al otro lado.`);
    if (h) return say(`Acerca el punto verde al blanco. La recta que pasa por los dos tiene pendiente ${round(tilt()).replace("-", "−")}.`);
    const width = trail.length ? Math.max(...trail.map(([x]) => x)) - Math.min(...trail.map(([x]) => x)) : 0;
    if (width > 2.6) return say(curve.corner ? "La pendiente salta de −1 a 1 justo en la esquina, donde no hay derivada." : `La línea amarilla es la derivada: ${curve.answer}. Guarda la pendiente de cada punto.`);
    return say("Los dos puntos se juntaron y la recta ya es la tangente. Arrastra el punto blanco por la curva: la pendiente va dejando un rastro.");
  }

  function choose(next) {
    curve = next;
    ({ a, h } = curve);
    trail = [];
    sides = new Set();
    tell();
  }

  function bring(x) {
    const limit = Math.max(-EDGE, Math.min(EDGE, x));
    const gap = limit - a;
    if (Math.abs(gap) < CLOSE) {
      if (atCorner()) {
        sides.add(Math.sign(h) || 1);
        h = (Math.sign(h) || 1) * 0.02;
      } else {
        h = 0;
        trail.push([a, curve.slope(a)]);
      }
    } else h = gap;
    tell();
  }

  function slide(x) {
    let next = Math.max(-EDGE, Math.min(EDGE, x));
    if (curve.corner && Math.abs(next) < 0.06) next = h ? 0 : 0.0001 * (Math.sign(next) || 1);
    if (!h) {
      const steps = Math.max(1, Math.ceil(Math.abs(next - a) / 0.02));
      for (let k = 1; k <= steps; k += 1) {
        const x = a + ((next - a) * k) / steps;
        trail.push([x, curve.slope(x)]);
      }
    } else if (next + h > EDGE || next + h < -EDGE) h = -h;
    a = next;
    if (h) sides = new Set();
    tell();
  }

  tell();
  return {
    label: "Una curva con dos puntos y la recta que pasa por ellos. Con izquierda y derecha se mueve el punto verde; con arriba y abajo, el blanco.",
    actions: [
      ["Separar los puntos", () => {
        h = a + 1.2 > EDGE ? -1.2 : 1.2;
        if (curve.corner && Math.abs(a) < 0.06) a = 0;
        tell();
      }],
      ["Otra función", () => {
        turn = (turn + 1) % CURVES.length;
        choose(CURVES[turn]);
      }],
    ],
    resize(width, height) {
      size = [width, height];
      wide = width > height;
      unit = Math.min((wide ? width * 0.62 : width) / (2 * EDGE + 0.5), (wide ? height : height - 120) / 6.4);
      center = wide ? [width * 0.33, height * 0.56] : [width / 2, 130 + (height - 130) * 0.54];
    },
    press(x) {
      const value = (x - center[0]) / unit;
      const toGreen = Math.abs(value - (a + h));
      const toWhite = Math.abs(value - a);
      held = h && toGreen <= toWhite ? { move: bring, off: 0 } : { move: slide, off: toWhite < 0.4 ? a - value : 0 };
      held.move(value + held.off);
    },
    move(x) {
      if (held) held.move((x - center[0]) / unit + held.off);
    },
    release() {
      held = null;
    },
    step(dx, dy) {
      if (dx) bring(a + h + dx * 0.1);
      else slide(a - dy * 0.1);
    },
    draw(pen) {
      const top = wide ? 0 : 112;
      pen.save();
      pen.beginPath();
      pen.rect(0, top, wide ? size[0] * 0.67 : size[0], size[1]);
      pen.clip();
      segment(pen, place(-EDGE - 1, 0), place(EDGE + 1, 0), DIM, 1.5);
      segment(pen, place(0, -6), place(0, 6), DIM, 1.5);
      pen.strokeStyle = AMBER;
      pen.globalAlpha = 0.75;
      pen.lineWidth = 3;
      pen.beginPath();
      trail.forEach(([x, y], k) => {
        const before = trail[k - 1];
        const joined = before && Math.abs(before[0] - x) < 0.2 && Math.abs(before[1] - y) < 0.6;
        if (joined) pen.lineTo(...place(x, y));
        else pen.moveTo(...place(x, y));
      });
      pen.stroke();
      pen.globalAlpha = 1;
      graph(pen, curve.rule, -EDGE, EDGE, place, BLUE, 4);
      const s = tilt();
      const base = curve.rule(a);
      const far = 9 / Math.hypot(1, s);
      segment(pen, place(a - far, base - s * far), place(a + far, base + s * far), INK, 2.5);
      const ended = curve.rule(a + h);
      if (Math.abs(h) > 0.1) {
        segment(pen, place(a, base), place(a + h, base), GREEN, 2.5, [6, 5]);
        segment(pen, place(a + h, base), place(a + h, ended), RED, 2.5, [6, 5]);
      }
      if (!h) disk(pen, place(a, s), 5, AMBER);
      if (h) disk(pen, place(a + h, ended), 10, GREEN);
      disk(pen, place(a, base), 9, INK);
      pen.restore();
      const rows = [["h", round(h), GREEN], ["pendiente", round(s), AMBER]];
      if (wide) {
        const letter = Math.min(size[0] * 0.034, 34);
        const x = size[0] * 0.71;
        formula(pen, curve.name, x, size[1] * 0.22, letter, BLUE);
        rows.forEach(([name, value, color], k) => {
          const y = size[1] * (0.42 + 0.22 * k);
          if (name === "h") write(pen, name, x, y, letter * 0.8, color, { italic: true });
          else write(pen, name, x, y, letter * 0.8, color);
          write(pen, value.replace("-", "−"), x, y + letter * 1.35, letter * 1.5, INK);
        });
        if (!h && curve.answer) formula(pen, curve.answer, x, size[1] * 0.88, letter, AMBER);
      } else {
        formula(pen, curve.name, 18, 34, 24, BLUE);
        if (!h && curve.answer) formula(pen, curve.answer, size[0] - 18, 34, 22, AMBER, "right");
        formula(pen, `h = ${round(h)}`, 18, 78, 22, GREEN);
        write(pen, `pendiente ${round(s).replace("-", "−")}`, size[0] - 18, 78, 22, INK, { align: "right" });
      }
      return false;
    },
  };
}
