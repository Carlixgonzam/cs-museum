export const INK = "#ffffff";
export const MUTED = "#8b949e";
export const DIM = "#3a414a";
export const BLUE = "#3b7dd8";
export const TEAL = "#1f9e89";
export const GREEN = "#5cc48e";
export const AMBER = "#f7d96f";
export const ORANGE = "#c8734a";
export const RED = "#e06c5e";

const PIECES = {
  "a-star": () => import("./a-star.js"),
  eigenvalues: () => import("./eigenvalues.js"),
  "derivative-definition": () => import("./derivative.js"),
  "binary-search-trees": () => import("./search-tree.js"),
  "finite-automata": () => import("./automaton.js"),
  "taylor-series": () => import("./taylor.js"),
  euclid: () => import("./euclid.js"),
  "vector-fields": () => import("./flow.js"),
  "hill-climbing": () => import("./hills.js"),
  "simulated-annealing": () => import("./hills.js"),
  "lagrange-multipliers": () => import("./lagrange.js"),
};

export function canTouch(piece) {
  return piece in PIECES;
}

export function write(pen, text, x, y, size, color = INK, { italic = false, align = "left" } = {}) {
  pen.font = `${italic ? "italic " : ""}${size}px "LM Roman", KaTeX_Main, KaTeX_Math, serif`;
  pen.textAlign = align;
  pen.textBaseline = "middle";
  pen.fillStyle = color;
  pen.fillText(text, x, y);
}

export function formula(pen, text, x, y, size, color = INK, align = "left") {
  const parts = text.replaceAll("-", "−").match(/sin|cos|\^.|[a-zλπ]|′|[^a-zλπ^′]+/gi).map((piece) => {
    const raised = piece[0] === "^" || piece === "′";
    const part = piece[0] === "^" ? piece[1] : piece;
    const tall = raised ? size * 0.7 : size;
    const italic = part.length === 1 && /[a-zλπ]/i.test(part);
    pen.font = `${italic ? "italic " : ""}${tall}px "LM Roman", KaTeX_Main, KaTeX_Math, serif`;
    return { part, italic, tall, lift: raised ? size * 0.35 : 0, wide: pen.measureText(part).width + (part === "f" ? size * 0.1 : 0) };
  });
  const total = parts.reduce((sum, { wide }) => sum + wide, 0);
  let at = x - (align === "center" ? total / 2 : align === "right" ? total : 0);
  for (const { part, italic, tall, lift, wide } of parts) {
    write(pen, part, at, y - lift, tall, color, { italic });
    at += wide;
  }
  return total;
}

export function disk(pen, [x, y], radius, fill, edge = null, thick = 2) {
  pen.beginPath();
  pen.arc(x, y, radius, 0, 7);
  pen.fillStyle = fill;
  pen.fill();
  if (!edge) return;
  pen.strokeStyle = edge;
  pen.lineWidth = thick;
  pen.stroke();
}

export function segment(pen, from, to, color, thick, dashes = []) {
  pen.strokeStyle = color;
  pen.lineWidth = thick;
  pen.setLineDash(dashes);
  pen.beginPath();
  pen.moveTo(...from);
  pen.lineTo(...to);
  pen.stroke();
  pen.setLineDash([]);
}

export function arrowHead(pen, [x, y], [ux, uy], size, color) {
  pen.fillStyle = color;
  pen.beginPath();
  pen.moveTo(x, y);
  pen.lineTo(x - ux * size - uy * size * 0.45, y - uy * size + ux * size * 0.45);
  pen.lineTo(x - ux * size + uy * size * 0.45, y - uy * size - ux * size * 0.45);
  pen.fill();
}

export function graph(pen, rule, low, high, place, color, thick, steps = 400) {
  pen.strokeStyle = color;
  pen.lineWidth = thick;
  pen.lineJoin = "round";
  pen.beginPath();
  for (let k = 0; k <= steps; k += 1) {
    const x = low + ((high - low) * k) / steps;
    const [px, py] = place(x, rule(x));
    const inside = Math.max(-4000, Math.min(4000, py));
    if (k) pen.lineTo(px, inside);
    else pen.moveTo(px, inside);
  }
  pen.stroke();
}

export function near(a, b) {
  return Math.hypot(a[0] - b[0], a[1] - b[1]);
}

export async function openBoard(piece, frame, note, buttons) {
  const [{ start }] = await Promise.all([
    PIECES[piece](),
    document.fonts.load('20px "LM Roman"'),
    document.fonts.load('italic 20px "LM Roman"'),
    document.fonts.load("italic 20px KaTeX_Math", "λπ"),
    document.fonts.load("20px KaTeX_Main", "′∇"),
  ]);
  const canvas = document.createElement("canvas");
  canvas.className = "touch-board";
  canvas.tabIndex = 0;
  frame.append(canvas);
  const pen = canvas.getContext("2d");
  let width = 0;
  let height = 0;
  let waiting = 0;

  const paint = () => {
    waiting = 0;
    if (!width) return;
    pen.setTransform(devicePixelRatio, 0, 0, devicePixelRatio, 0, 0);
    pen.clearRect(0, 0, width, height);
    if (game.draw(pen, performance.now())) redraw();
  };
  const redraw = () => {
    waiting ||= requestAnimationFrame(paint);
  };
  const say = (text) => {
    if (note.textContent !== text) note.textContent = text;
  };
  const game = start({ redraw, say });
  canvas.setAttribute("role", "img");
  canvas.setAttribute("aria-label", game.label);

  const fit = () => {
    width = canvas.clientWidth;
    height = canvas.clientHeight;
    if (!width) return;
    canvas.width = Math.round(width * devicePixelRatio);
    canvas.height = Math.round(height * devicePixelRatio);
    game.resize(width, height);
    redraw();
  };
  const spot = (event) => {
    const box = canvas.getBoundingClientRect();
    return [event.clientX - box.left, event.clientY - box.top];
  };
  let finger = null;
  canvas.addEventListener("pointerdown", (event) => {
    if (finger !== null || event.button) return;
    finger = event.pointerId;
    canvas.setPointerCapture(finger);
    game.press(...spot(event));
    redraw();
  });
  canvas.addEventListener("pointermove", (event) => {
    if (event.pointerId !== finger) return;
    game.move(...spot(event));
    redraw();
  });
  for (const end of ["pointerup", "pointercancel"]) {
    canvas.addEventListener(end, (event) => {
      if (event.pointerId !== finger) return;
      finger = null;
      game.release();
      redraw();
    });
  }
  canvas.addEventListener("keydown", (event) => {
    const steps = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
    if (event.metaKey || event.ctrlKey || event.altKey) return;
    if (steps[event.key]) game.step(...steps[event.key]);
    else if (!game.type?.(event.key)) return;
    event.preventDefault();
    redraw();
  });
  for (const [name, run] of [...game.actions].reverse()) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = name;
    button.addEventListener("click", () => {
      run();
      redraw();
    });
    buttons.prepend(button);
  }
  const watch = new ResizeObserver(fit);
  watch.observe(canvas);
  return () => {
    watch.disconnect();
    cancelAnimationFrame(waiting);
    canvas.remove();
    note.textContent = "";
    buttons.querySelectorAll("button:not([data-player])").forEach((button) => button.remove());
  };
}
