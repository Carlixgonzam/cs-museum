import { wantsStillness } from "../common.js";
import { AMBER, BLUE, disk, GREEN, INK, MUTED, near, ORANGE, segment, write } from "./board.js";

const FIRST = [50, 30, 70, 20, 40, 60, 80];
const MOST = 15;

function grow(keys) {
  const nodes = new Map();
  for (const key of keys) {
    let at = keys[0];
    if (!nodes.size) {
      nodes.set(key, { key, depth: 0, parent: null });
      continue;
    }
    for (;;) {
      const side = key < at ? "left" : "right";
      const node = nodes.get(at);
      if (node[side] === undefined) {
        node[side] = key;
        nodes.set(key, { key, depth: node.depth + 1, parent: at });
        break;
      }
      at = node[side];
    }
  }
  return nodes;
}

function descend(nodes, root, key) {
  const way = [];
  let at = root;
  while (at !== undefined) {
    way.push(at);
    if (at === key) break;
    at = nodes.get(at)[key < at ? "left" : "right"];
  }
  return way;
}

export function start({ say, redraw }) {
  let keys = [...FIRST];
  let nodes = grow(keys);
  let spots = new Map();
  let goals = new Map();
  let pick = null;
  let holding = false;
  let size = [0, 0];
  let edge = 30;
  let ground = 0;
  let radius = 18;
  let note = "";

  const across = (key) => edge + ((key - 1) / 98) * (size[0] - 2 * edge);
  const height = () => Math.max(0, ...[...nodes.values()].map(({ depth }) => depth + 1));

  function arrange() {
    const levels = Math.max(height(), 4);
    const top = radius + 16;
    const gap = Math.min(radius * (size[0] > size[1] ? 4.4 : 6.4), (ground - 34 - radius - top) / Math.max(levels - 1, 1));
    const rows = [];
    for (const node of nodes.values()) (rows[node.depth] ??= []).push(node.key);
    goals = new Map();
    rows.forEach((row, depth) => {
      row.sort((a, b) => a - b);
      const xs = row.map(across);
      const apart = radius * 2 + 4;
      for (let round = 0; round < 12; round += 1) {
        for (let k = 1; k < xs.length; k += 1) {
          const lack = apart - (xs[k] - xs[k - 1]);
          if (lack <= 0) continue;
          xs[k - 1] -= lack / 2;
          xs[k] += lack / 2;
        }
        for (let k = 0; k < xs.length; k += 1) xs[k] = Math.max(radius + 4, Math.min(size[0] - radius - 4, xs[k]));
      }
      row.forEach((key, k) => goals.set(key, [xs[k], top + gap * depth]));
    });
    for (const [key, goal] of goals) if (!spots.has(key) || wantsStillness()) spots.set(key, spots.has(key) || !pick ? goal : [across(key), ground]);
    for (const key of spots.keys()) if (!goals.has(key)) spots.delete(key);
    redraw();
  }

  function tell() {
    if (!keys.length) return say("El árbol está vacío. Toca la recta numérica: la primera llave queda arriba, en la raíz.");
    if (pick !== null) {
      const way = descend(nodes, keys[0], pick);
      if (way.at(-1) === pick) return say(`El ${pick} está en el árbol: aparece en ${way.length} ${way.length === 1 ? "comparación" : "comparaciones"}.`);
      const turns = way.slice(-3).map((key) => `${pick < key ? "menor" : "mayor"} que ${key}`);
      return say(`${pick} es ${way.length > 3 ? "… " : ""}${turns.join(", ")}. ${holding ? "Suelta y se queda ahí." : ""}`);
    }
    const tall = height();
    const best = Math.ceil(Math.log2(keys.length + 1));
    const facts = `${note}${keys.length} ${keys.length === 1 ? "llave" : "llaves"}, altura ${tall}.`;
    if (keys.length >= 4 && tall === keys.length) return say(`${facts} Ya no parece un árbol: es una lista, y buscar puede costar ${tall} pasos.`);
    if (keys.length >= 3 && tall === best) return say(`${facts} Más bajo no se puede. Las mismas llaves en orden quedan muy distintas: pruébalo.`);
    if (keys.length < 3) return say(`${facts} Desliza el dedo o el mouse por la recta para meter otra.`);
    return say(`${facts} Lo más bajo posible es ${best}. Desliza el dedo o el mouse por la recta para meter otra llave.`);
  }

  function rebuild(order, text = "") {
    keys = order;
    nodes = grow(keys);
    pick = null;
    note = text;
    arrange();
    tell();
  }

  function insert() {
    if (pick === null) return;
    if (!nodes.has(pick) && keys.length >= MOST) {
      pick = null;
      say(`Ya hay ${MOST} llaves y no caben más. Vacía el árbol para empezar otro.`);
      return;
    }
    if (!nodes.has(pick)) {
      keys = [...keys, pick];
      nodes = grow(keys);
      arrange();
      pick = null;
      note = "";
      tell();
      return;
    }
    tell();
    pick = null;
  }

  function choose(x) {
    pick = Math.round(1 + ((x - edge) / (size[0] - 2 * edge)) * 98);
    pick = Math.max(1, Math.min(99, pick));
    note = "";
    tell();
  }

  tell();
  return {
    label: "Un árbol binario de búsqueda sobre una recta del 1 al 99. Con izquierda y derecha se escoge una llave y con abajo se mete.",
    actions: [
      ["Meterlas en orden", () => rebuild([...keys].sort((a, b) => a - b), "En orden: ")],
      ["Al azar", () => {
        const mixed = [...keys];
        for (let k = mixed.length - 1; k > 0; k -= 1) {
          const other = Math.floor(Math.random() * (k + 1));
          [mixed[k], mixed[other]] = [mixed[other], mixed[k]];
        }
        rebuild(mixed, "Al azar: ");
      }],
      ["Vaciar", () => rebuild([])],
    ],
    resize(width, tall) {
      size = [width, tall];
      radius = width > tall ? 22 : 15;
      edge = radius + 10;
      ground = tall - 46;
      spots = new Map();
      arrange();
    },
    press(x, y) {
      const touched = [...spots].find(([, spot]) => near(spot, [x, y]) < radius + 6);
      holding = true;
      if (touched) {
        pick = touched[0];
        tell();
      } else choose(x);
    },
    move(x) {
      if (holding) choose(x);
    },
    release() {
      holding = false;
      insert();
    },
    step(dx, dy) {
      if (dx) {
        pick = Math.max(1, Math.min(99, (pick ?? keys[0] ?? 50) + dx));
        tell();
      } else if (dy > 0) insert();
    },
    type(key) {
      if (key !== "Enter") return false;
      insert();
      return true;
    },
    draw(pen) {
      let moving = false;
      for (const [key, goal] of goals) {
        const spot = spots.get(key);
        if (near(spot, goal) > 0.5) {
          moving = true;
          spots.set(key, [spot[0] + (goal[0] - spot[0]) * 0.14, spot[1] + (goal[1] - spot[1]) * 0.14]);
        } else spots.set(key, goal);
      }
      const way = pick === null || !keys.length ? [] : descend(nodes, keys[0], pick);
      segment(pen, [edge, ground], [size[0] - edge, ground], MUTED, 2);
      for (let mark = 10; mark < 100; mark += 10) {
        segment(pen, [across(mark), ground - 5], [across(mark), ground + 5], MUTED, 1.5);
        write(pen, String(mark), across(mark), ground + 22, radius > 18 ? 17 : 14, MUTED, { align: "center" });
      }
      for (const key of keys) disk(pen, [across(key), ground], 4, AMBER);
      for (const node of nodes.values()) {
        if (node.parent === null) continue;
        const lit = way.includes(node.key);
        segment(pen, spots.get(node.parent), spots.get(node.key), lit ? AMBER : node.key < node.parent ? BLUE : ORANGE, lit ? 4 : 2.5);
      }
      for (const node of nodes.values()) {
        const found = node.key === pick;
        const lit = way.includes(node.key);
        disk(pen, spots.get(node.key), radius, "#000", found ? GREEN : lit ? AMBER : INK, lit ? 4 : 2.5);
        write(pen, String(node.key), spots.get(node.key)[0], spots.get(node.key)[1] + 1, radius * 0.95, INK, { align: "center" });
      }
      if (pick !== null) {
        const x = across(pick);
        const last = way.at(-1);
        if (last !== undefined && last !== pick) {
          const from = spots.get(last);
          const landing = [x + (Math.abs(x - from[0]) < radius ? Math.sign(pick - last) * radius : 0), Math.min(from[1] + radius * 3.4, ground - radius * 4)];
          segment(pen, from, landing, AMBER, 2, [5, 5]);
          disk(pen, from, radius, "#000", AMBER, 4);
          write(pen, String(last), from[0], from[1] + 1, radius * 0.95, INK, { align: "center" });
          pen.setLineDash([4, 4]);
          disk(pen, landing, radius, "#000", GREEN, 2);
          pen.setLineDash([]);
        }
        segment(pen, [x, ground], [x, ground - radius * 0.9], GREEN, 2);
        disk(pen, [x, ground - radius * 1.6], radius, "#000", GREEN, 3.5);
        write(pen, String(pick), x, ground - radius * 1.6 + 1, radius * 0.95, GREEN, { align: "center" });
      }
      return moving;
    },
  };
}
