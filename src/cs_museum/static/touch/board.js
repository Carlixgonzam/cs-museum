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
};

export function canTouch(piece) {
  return piece in PIECES;
}

export function write(pen, text, x, y, size, color = INK, { italic = false, align = "left" } = {}) {
  pen.font = `${italic ? "italic " : ""}${size}px "LM Roman", serif`;
  pen.textAlign = align;
  pen.textBaseline = "middle";
  pen.fillStyle = color;
  pen.fillText(text, x, y);
}

export async function openBoard(piece, frame, note, buttons) {
  const [{ start }] = await Promise.all([
    PIECES[piece](),
    document.fonts.load('20px "LM Roman"'),
    document.fonts.load('italic 20px "LM Roman"'),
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
    if (!steps[event.key]) return;
    event.preventDefault();
    game.step(...steps[event.key]);
    redraw();
  });
  for (const [name, run] of game.actions) {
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
