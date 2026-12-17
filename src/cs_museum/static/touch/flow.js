import { AMBER, arrowHead, disk, DIM, formula, GREEN, INK, near, segment, TEAL } from "./board.js";

const MOST = 24;
const STEP = 0.01;

const FIELDS = [
  {
    name: "F(x, y) = (-y, x)",
    rule: (x, y) => [-y, x],
    life: 4 * Math.PI,
    tell(all, last) {
      if (all.length > 1 && last.age > 2 * Math.PI) return "Todas tardan lo mismo en dar la vuelta: la que está más lejos recorre más, pero va más rápido.";
      if (last.age > 2 * Math.PI) return "Volvió al punto de partida. Suelta otra más lejos y mira cuál llega primero.";
      return "Una línea de flujo siempre va por donde dice la flecha. Aquí da vueltas en círculo.";
    },
  },
  {
    name: "F(x, y) = (x, -y)",
    rule: (x, y) => [x, -y],
    life: 9,
    tell(all, last) {
      const still = all.find(({ from }) => from[0] === 0);
      if (still) return "Lo lograste: en el eje vertical las flechas apuntan al centro y la partícula no se escapa.";
      if (last.age > 1.5 || last.gone) return "Se escapó hacia un lado. Reto: suelta una que no se escape.";
      return "Baja hacia el centro y también se abre hacia un lado.";
    },
  },
  {
    name: "F(x, y) = (y, -sin x)",
    rule: (x, y) => [y, -Math.sin(x)],
    life: 16,
    tell(all, last) {
      const turns = ({ from: [x, y] }) => (y * y) / 2 - Math.cos(x) > 1;
      const both = all.some(turns) && all.some((one) => !turns(one));
      if (both) return "Es un péndulo: x es el ángulo y y es la velocidad. Con poco impulso se mece y con mucho da la vuelta completa.";
      if (turns(last)) return "Esta lleva tanto impulso que pasa de largo. Suelta otra cerca del centro.";
      return "Esta se mece alrededor de un punto. Suelta otra más arriba, con más velocidad.";
    },
  },
  {
    name: "F(x, y) = (y, (1 - x²)y - x)",
    rule: (x, y) => [y, (1 - x * x) * y - x],
    life: 22,
    tell(all, last) {
      const settled = all.filter(({ age }) => age > 10).length;
      if (settled > 1) return "De cerca o de lejos, todas terminan en la misma vuelta. Esa curva se llama ciclo límite.";
      if (last.age > 10) return "Ya no cambia de vuelta. Suelta otra más adentro o más afuera.";
      return "Síguela un rato: al comienzo cambia de tamaño.";
    },
  },
];

function advance(rule, [x, y]) {
  const [a, b] = rule(x, y);
  const [c, d] = rule(x + (STEP * a) / 2, y + (STEP * b) / 2);
  const [e, f] = rule(x + (STEP * c) / 2, y + (STEP * d) / 2);
  const [g, h] = rule(x + STEP * e, y + STEP * f);
  return [x + (STEP * (a + 2 * c + 2 * e + g)) / 6, y + (STEP * (b + 2 * d + 2 * f + h)) / 6];
}

export function start({ say }) {
  let turn = 0;
  let field = FIELDS[0];
  let drops = [];
  let unit = 1;
  let size = [0, 0];
  let wide = true;
  let before = 0;
  let cursor = [1, 1];
  let keys = false;

  const place = ([x, y]) => [size[0] / 2 + unit * x, size[1] / 2 - unit * y];
  const back = (x, y) => [(x - size[0] / 2) / unit, (size[1] / 2 - y) / unit];
  const moving = (one) => !one.gone && !one.still && one.age < field.life;

  function tell() {
    const last = drops.at(-1);
    if (!last) return say("Toca cualquier punto para soltar una partícula, o arrastra para soltar varias.");
    if (last.still) return say("Ahí la flecha mide cero: la partícula se queda quieta.");
    return say(field.tell(drops, last));
  }

  function drop([x, y]) {
    const from = [Math.abs(x) < 8 / unit ? 0 : x, Math.abs(y) < 8 / unit ? 0 : y];
    const still = Math.hypot(...field.rule(...from)) < 0.02;
    drops.push({ from, now: from, trail: [from], age: 0, still, gone: false });
    drops = drops.slice(-MOST);
    tell();
  }

  function run(seconds) {
    const count = Math.round(seconds / STEP);
    for (const one of drops) {
      for (let k = 0; k < count && moving(one); k += 1) {
        one.now = advance(field.rule, one.now);
        one.age += STEP;
        if (near(one.now, one.trail.at(-1)) > 0.04) one.trail.push(one.now);
        const [px, py] = place(one.now);
        one.gone = px < -60 || py < -60 || px > size[0] + 60 || py > size[1] + 60;
      }
    }
  }

  function arrows(pen) {
    const gap = 0.5;
    const across = Math.ceil(size[0] / 2 / unit / gap);
    const up = Math.ceil(size[1] / 2 / unit / gap);
    for (let i = -across; i <= across; i += 1) {
      for (let j = -up; j <= up; j += 1) {
        const [vx, vy] = field.rule(i * gap, j * gap);
        const speed = Math.hypot(vx, vy);
        if (speed < 0.01) continue;
        const long = unit * gap * (0.3 + 0.5 * Math.tanh(speed / 2.5));
        const way = [vx / speed, -vy / speed];
        const [px, py] = place([i * gap, j * gap]);
        const color = speed < 1.6 ? TEAL : GREEN;
        const tip = [px + (way[0] * long) / 2, py + (way[1] * long) / 2];
        pen.globalAlpha = 0.45 + 0.4 * Math.tanh(speed / 3);
        segment(pen, [px - (way[0] * long) / 2, py - (way[1] * long) / 2], [tip[0] - way[0] * 4, tip[1] - way[1] * 4], color, 1.6);
        arrowHead(pen, tip, way, 7, color);
      }
    }
    pen.globalAlpha = 1;
  }

  tell();
  return {
    label: "Un campo de flechas. Con las flechas del teclado se mueve la mira y con la tecla Enter se suelta una partícula.",
    actions: [
      ["Otro campo", () => {
        turn = (turn + 1) % FIELDS.length;
        field = FIELDS[turn];
        drops = [];
        tell();
      }],
      ["Borrar", () => {
        drops = [];
        tell();
      }],
    ],
    resize(width, height) {
      size = [width, height];
      wide = width > height;
      unit = wide ? height / 6.6 : width / 6.8;
    },
    press(x, y) {
      keys = false;
      drop(back(x, y));
    },
    move(x, y) {
      const spot = back(x, y);
      if (near(spot, drops.at(-1)?.from ?? [99, 99]) > 0.45) drop(spot);
    },
    release() {},
    step(dx, dy) {
      keys = true;
      cursor = [cursor[0] + dx * 0.25, cursor[1] - dy * 0.25];
    },
    type(key) {
      if (key !== "Enter" && key !== " ") return false;
      drop(cursor);
      return true;
    },
    draw(pen, now) {
      const active = drops.some(moving);
      if (active && before) run(Math.min(0.05, (now - before) / 1000) * 1.5);
      before = active ? now : 0;
      if (active) tell();
      segment(pen, [0, size[1] / 2], [size[0], size[1] / 2], DIM, 1.5);
      segment(pen, [size[0] / 2, 0], [size[0] / 2, size[1]], DIM, 1.5);
      arrows(pen);
      pen.lineJoin = "round";
      pen.strokeStyle = AMBER;
      pen.lineWidth = 3;
      for (const { trail, now: spot } of drops) {
        pen.beginPath();
        for (const point of trail) pen.lineTo(...place(point));
        pen.lineTo(...place(spot));
        pen.stroke();
      }
      for (const { now: spot } of drops) disk(pen, place(spot), 7, AMBER, "#000", 2);
      if (keys) disk(pen, place(cursor), 9, "transparent", INK, 2);
      const letter = wide ? 25 : 20;
      const long = formula(pen, field.name, 18, -100, letter);
      pen.fillStyle = "#000";
      pen.fillRect(0, 0, long + 36, letter * 2);
      formula(pen, field.name, 18, letter, letter);
      return active;
    },
  };
}
