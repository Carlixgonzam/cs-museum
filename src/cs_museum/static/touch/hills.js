import { AMBER, BLUE, disk, GREEN, INK, MUTED, ORANGE, RED, segment, write } from "./board.js";

const POINTS = 161;
const CROWD = 60;
const COOLING = 440;
const HOT = 0.6;
const LANDS = [
  [[0.55, 18, 11], [0.6, 67, 11], [0.95, 115, 13], [0.4, 147, 7], [0.1, 90, 60]],
  [[0.9, 24, 9], [0.45, 62, 14], [0.6, 100, 10], [0.5, 138, 12]],
  [[0.5, 30, 16], [0.62, 84, 18], [0.5, 135, 16]],
];

const shape = (humps) => Array.from({ length: POINTS }, (_, i) => 0.04 + humps.reduce((sum, [tall, middle, wide]) => sum + tall * Math.exp(-(((i - middle) / wide) ** 2)), 0));

function bell() {
  return Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random());
}

export function start({ say }) {
  let turn = 0;
  let land = shape(LANDS[0]);
  let crowd = [];
  let way = "";
  let turnsDone = 0;
  let before = 0;
  let saved = 0;
  let scores = {};
  let last = null;
  let cursor = null;
  let size = [0, 0];
  let wide = true;

  const top = () => (wide ? 96 : 104);
  const floor = () => size[1] - 54;
  const place = (i, y) => [(i / (POINTS - 1)) * size[0], floor() - y * (floor() - top())];
  const peak = () => Math.max(...land);
  const arrived = () => crowd.filter((i) => land[i] > peak() - 0.012).length;
  const heat = () => HOT * (1 - Math.min(1, turnsDone / COOLING)) ** 2 + 0.002;

  function tell() {
    const { climb, cool } = scores;
    if (way) return say(way === "climb" ? "Cada una sube mientras pueda y se detiene en el primer pico." : "Caliente, acepta casi cualquier paso. Al enfriarse, ya solo sube.");
    if (climb === undefined && cool === undefined) return say("Suelta 60 partículas y cuenta cuántas llegan a la cima. También puedes dibujar las montañas con el dedo o el mouse.");
    if (cool === undefined) return say(climb === CROWD ? "Llegaron todas: con un solo pico, subir siempre alcanza. Dibuja otro más bajo al lado." : `Solo subiendo, ${climb} de ${CROWD} llegaron a la cima. Las demás se quedaron en otro pico. Prueba ahora con recocido.`);
    if (climb === undefined) return say(`Con recocido, ${cool} de ${CROWD} llegaron a la cima. Compara con solo subir.`);
    if (cool <= CROWD / 3) return say(`Lo lograste: aquí el recocido también se pierde. Solo ${cool} de ${CROWD} llegaron a la cima.`);
    return say(`Solo subir: ${climb} de ${CROWD}. Recocido: ${cool} de ${CROWD}. Reto: dibuja unas montañas en las que el recocido también falle.`);
  }

  function reset() {
    crowd = [];
    way = "";
    scores = {};
    tell();
  }

  function release(next) {
    crowd = Array.from({ length: CROWD }, (_, k) => Math.round(((k + 0.5) / CROWD) * (POINTS - 1)));
    way = next;
    turnsDone = 0;
    before = 0;
    saved = 0;
    last = null;
    tell();
  }

  function uphill(i) {
    let best = i;
    for (const near of [i - 1, i + 1]) if (land[near] > land[best]) best = near;
    return best;
  }

  function wander(i) {
    const next = Math.max(0, Math.min(POINTS - 1, Math.round(i + bell() * 11)));
    const change = land[next] - land[i];
    return change > 0 || Math.random() < Math.exp(change / heat()) ? next : i;
  }

  function advance() {
    turnsDone += 1;
    const cooling = way === "cool" && turnsDone <= COOLING;
    const next = crowd.map(cooling ? wander : uphill);
    const stopped = !cooling && next.every((i, k) => i === crowd[k]);
    crowd = next;
    if (!stopped) return;
    scores[way] = arrived();
    way = "";
    tell();
  }

  function raise(i, y) {
    for (let k = 0; k < POINTS; k += 1) {
      const weight = Math.exp(-(((k - i) / 2.2) ** 2));
      land[k] += (y - land[k]) * weight;
    }
  }

  function paint(x, y) {
    const i = Math.max(0, Math.min(1, x / size[0])) * (POINTS - 1);
    const tall = Math.max(0.02, Math.min(1, (floor() - y) / (floor() - top())));
    if (!last) raise(i, tall);
    else {
      const [from, height] = last;
      for (let k = Math.ceil(Math.min(from, i)); k <= Math.max(from, i); k += 1) {
        land[k] = i === from ? tall : height + ((tall - height) * (k - from)) / (i - from);
      }
    }
    last = [i, tall];
  }

  function smooth() {
    const best = peak();
    const summit = land.indexOf(best);
    for (let pass = 0; pass < 3; pass += 1) land = land.map((y, i) => ((land[i - 1] ?? y) + 2 * y + (land[i + 1] ?? y)) / 4);
    raise(summit, best);
  }

  tell();
  return {
    label: "Unas montañas en las que se sueltan 60 partículas. Con izquierda y derecha se escoge un lugar y con arriba y abajo cambia su altura.",
    actions: [
      ["Solo subir", () => release("climb")],
      ["Recocido", () => release("cool")],
      ["Otras montañas", () => {
        turn = (turn + 1) % LANDS.length;
        land = shape(LANDS[turn]);
        reset();
      }],
    ],
    resize(width, height) {
      size = [width, height];
      wide = width > height;
    },
    press(x, y) {
      cursor = null;
      last = null;
      reset();
      paint(x, y);
    },
    move(x, y) {
      paint(x, y);
    },
    release() {
      smooth();
      last = null;
    },
    step(dx, dy) {
      cursor = Math.max(0, Math.min(POINTS - 1, (cursor ?? 80) + dx * 4));
      if (!dy) return;
      reset();
      raise(cursor, Math.max(0.02, Math.min(1, land[cursor] - dy * 0.06)));
    },
    draw(pen, now) {
      if (way) {
        if (before) saved += Math.min(60, now - before) / (way === "cool" ? 11 : 24);
        before = now;
        for (; saved >= 1 && way; saved -= 1) advance();
      }
      const [width, height] = size;
      pen.beginPath();
      pen.moveTo(0, height);
      land.forEach((y, i) => pen.lineTo(...place(i, y)));
      pen.lineTo(width, height);
      pen.fillStyle = "#1d2228";
      pen.fill();
      pen.lineJoin = "round";
      pen.strokeStyle = MUTED;
      pen.lineWidth = 3;
      pen.beginPath();
      land.forEach((y, i) => pen.lineTo(...place(i, y)));
      pen.stroke();

      const best = peak();
      const warm = heat() / HOT;
      const shade = way !== "cool" ? INK : warm > 0.4 ? RED : warm > 0.1 ? ORANGE : BLUE;
      const heaps = new Map();
      for (const i of crowd) heaps.set(i, (heaps.get(i) ?? 0) + 1);
      for (const [i, count] of heaps) {
        const [px, py] = place(i, land[i]);
        const done = !way;
        disk(pen, [px, py - 7], 7, done ? (land[i] > best - 0.012 ? GREEN : RED) : shade, "#000", 1.5);
        if (done && count > 1) write(pen, String(count), px, py - 30, wide ? 24 : 21, land[i] > best - 0.012 ? GREEN : RED, { align: "center" });
      }
      if (cursor !== null) segment(pen, place(cursor, 0), place(cursor, land[cursor]), AMBER, 2, [5, 5]);

      const letter = wide ? 24 : 20;
      const rows = [["solo subir", scores.climb], ["recocido", scores.cool]];
      rows.forEach(([name, score], k) => {
        const y = 28 + k * letter * 1.4;
        write(pen, name, 18, y, letter, MUTED);
        write(pen, score === undefined ? "–" : `${score} de ${CROWD}`, 18 + letter * 5, y, letter, INK);
      });
      const long = wide ? width * 0.3 : width - 36;
      const left = wide ? (width - long) / 2 : 18;
      if (way === "cool") {
        pen.strokeStyle = MUTED;
        pen.lineWidth = 1.5;
        pen.strokeRect(left, height - 28, long, 12);
        pen.fillStyle = shade;
        pen.fillRect(left, height - 28, long * Math.min(1, warm), 12);
        write(pen, "temperatura", left, height - 43, wide ? 18 : 16, INK);
      }
      return Boolean(way);
    },
  };
}
