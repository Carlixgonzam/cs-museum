import { AMBER, BLUE, DIM, disk, formula, graph, GREEN, INK, MUTED, ORANGE, RED, segment, TEAL, write } from "./board.js";

const MOST = 17;
const CLOSE = 0.05;
const COLORS = [RED, ORANGE, AMBER, GREEN, TEAL, BLUE];

function factorials(values) {
  let below = 1;
  return values.map((value, n) => {
    below *= n || 1;
    return value / below;
  });
}

const CURVES = [
  {
    name: "sin x",
    rule: Math.sin,
    parts: (a) => factorials(Array.from({ length: MOST + 1 }, (_, n) => Math.sin(a + (n * Math.PI) / 2))),
    across: 7.4,
    narrow: 4.6,
    low: -2.6,
    high: 2.6,
    marks: [[-2 * Math.PI, "-2π"], [-Math.PI, "-π"], [Math.PI, "π"], [2 * Math.PI, "2π"]],
  },
  {
    name: "e^x",
    rule: Math.exp,
    parts: (a) => factorials(Array(MOST + 1).fill(Math.exp(a))),
    across: 4.6,
    narrow: 3,
    low: -2,
    high: 7,
    marks: [[-2, "-2"], [-1, "-1"], [1, "1"], [2, "2"]],
  },
  {
    name: "1/(1 + x²)",
    rule: (x) => 1 / (1 + x * x),
    parts: (a) => {
      const own = [1 / (1 + a * a)];
      for (let n = 1; n <= MOST; n += 1) own.push(-(2 * a * own[n - 1] + (own[n - 2] ?? 0)) / (1 + a * a));
      return own;
    },
    radius: (a) => Math.hypot(1, a),
    across: 3.4,
    narrow: 2.4,
    low: -0.9,
    high: 1.7,
    marks: [[-2, "-2"], [-1, "-1"], [1, "1"], [2, "2"]],
  },
];

export function start({ say }) {
  let turn = 0;
  let curve = CURVES[0];
  let a = 0;
  let degree = 1;
  let wide = true;
  let reach = 1;
  let place = () => [0, 0];
  let back = () => 0;
  let size = [0, 0];

  const shade = () => COLORS[Math.min(Math.floor(degree / 2), COLORS.length - 1)];

  function copy() {
    const parts = curve.parts(a).slice(0, degree + 1);
    return (x) => parts.reduceRight((sum, part) => sum * (x - a) + part, 0);
  }

  function stretch() {
    const fake = copy();
    const ends = [-1, 1].map((side) => {
      let x = a;
      while (Math.abs(x - a) < 12 && Math.abs(fake(x + side * 0.01) - curve.rule(x + side * 0.01)) < CLOSE) x += side * 0.01;
      return x;
    });
    return ends;
  }

  function tell() {
    const [low, high] = stretch();
    const fact = `Con grado ${degree}, las dos curvas van juntas en un tramo de ${(high - low).toFixed(1)}.`;
    if (curve.radius && degree >= 9) return say(`${fact} Aquí subir el grado no alcanza: la serie solo sirve a menos de ${curve.radius(a).toFixed(2)} del punto.`);
    if (degree === MOST) return say(`${fact} Ese es el grado más alto de esta pieza. Arrastra el punto para llevarte el tramo a otra parte.`);
    if (degree === 0) return say(`${fact} Solo copia la altura en el punto. Sube el grado para copiar también la pendiente.`);
    return say(`${fact} Sube el grado para alargarlo, o arrastra el punto por la curva.`);
  }

  function setDegree(next) {
    degree = Math.max(0, Math.min(MOST, next));
    tell();
  }

  function slide(x) {
    a = Math.max(-reach * 0.93, Math.min(reach * 0.93, x));
    if (Math.abs(a) < reach * 0.02) a = 0;
    tell();
  }

  function frame() {
    const [width, height] = size;
    const top = wide ? 14 : 84;
    const unit = (width - 20) / (2 * (wide ? curve.across : curve.narrow));
    const tall = (height - top - 36) / (curve.high - curve.low);
    reach = wide ? curve.across : curve.narrow;
    place = (x, y) => [width / 2 + unit * x, top + tall * (curve.high - y)];
    back = (x) => (x - width / 2) / unit;
    a = Math.max(-reach * 0.93, Math.min(reach * 0.93, a));
  }

  return {
    label: "Una función y su polinomio de Taylor. Con izquierda y derecha se mueve el punto; con arriba y abajo cambia el grado.",
    actions: [
      ["Subir el grado", () => setDegree(degree + 1)],
      ["Bajar el grado", () => setDegree(degree - 1)],
      ["Otra función", () => {
        turn = (turn + 1) % CURVES.length;
        curve = CURVES[turn];
        a = 0;
        degree = 1;
        frame();
        tell();
      }],
    ],
    resize(width, height) {
      size = [width, height];
      wide = width > height;
      frame();
      tell();
    },
    press(x) {
      slide(back(x));
    },
    move(x) {
      slide(back(x));
    },
    release() {},
    step(dx, dy) {
      if (dx) slide(a + dx * 0.1);
      else setDegree(degree - dy);
    },
    draw(pen) {
      const color = shade();
      const [low, high] = stretch();
      const top = wide ? 0 : 76;
      pen.save();
      pen.beginPath();
      pen.rect(0, top, size[0], size[1]);
      pen.clip();
      const ceiling = place(0, curve.high)[1] - 20;
      const floor = size[1];
      pen.fillStyle = color;
      pen.globalAlpha = 0.16;
      pen.fillRect(place(low, 0)[0], ceiling, place(high, 0)[0] - place(low, 0)[0], floor - ceiling);
      pen.globalAlpha = 1;
      segment(pen, place(-reach * 1.1, 0), place(reach * 1.1, 0), DIM, 1.5);
      segment(pen, place(0, curve.low - 2), place(0, curve.high + 2), DIM, 1.5);
      for (const [x, name] of curve.marks) {
        const [px, py] = place(x, 0);
        segment(pen, [px, py - 5], [px, py + 5], MUTED, 1.5);
        if (Math.abs(x) < reach * 0.97) formula(pen, name, px, size[1] - 18, 17, MUTED, "center");
      }
      graph(pen, curve.rule, -reach * 1.05, reach * 1.05, place, INK, 3);
      graph(pen, copy(), -reach * 1.05, reach * 1.05, place, color, 4.5, 700);
      const spot = place(a, curve.rule(a));
      segment(pen, [spot[0], place(0, 0)[1]], spot, MUTED, 1.5, [4, 4]);
      disk(pen, spot, 10, INK, color, 4);
      pen.restore();
      const letter = wide ? 25 : 22;
      const y = wide ? 34 : 26;
      formula(pen, curve.name, 18, y, letter);
      write(pen, `grado ${degree}`, 18, y + letter * 1.35, letter, color);
      formula(pen, `a = ${a.toFixed(2)}`, size[0] - 18, y, letter, INK, "right");
      return false;
    },
  };
}
