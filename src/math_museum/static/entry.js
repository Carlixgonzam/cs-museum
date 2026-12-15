import { escapeHtml, fetchJson, formatDate, museumRooms, refsText, roomLink } from "./common.js";
import { renderLatex } from "./render.js";

const entryId = location.pathname.split("/").pop();
const api = `/api/entries/${entryId}`;

const el = Object.fromEntries(
  ["wall", "title", "facts", "correct", "download", "pdf", "retranscribe", "log", "panels", "photos", "source", "latex",
    "unclear", "sheet", "topic-list", "topic-picker", "note", "message", "save"].map((id) => [id, document.getElementById(id)]),
);

let entry;
let course;
let rooms;
let current = 1;
let unsaved = false;
let previewTimer;

const busy = () => entry.status === "pending" || entry.status === "transcribing";

function showMessage(text, isError = false) {
  el.message.textContent = text;
  el.note.classList.toggle("error", isError);
  el.save.hidden = !unsaved;
  el.note.hidden = !text && !unsaved;
}

function markUnsaved() {
  unsaved = true;
  showMessage("Cambios sin guardar");
}

function fitTitle() {
  el.title.style.height = "auto";
  el.title.style.height = `${el.title.scrollHeight}px`;
}

function selectedTopics() {
  return [...el["topic-picker"].querySelectorAll("input:checked")].map((input) => input.value);
}

function drawFacts() {
  el.facts.textContent = `${course.name}, ${formatDate(entry.created)}. Nº\u00a0${entry.id}`;
  document.title = `${entry.title || entry.id} · Museo de matemáticas`;
}

function drawPhoto() {
  const src = `${api}/pages/${String(current).padStart(2, "0")}.jpg`;
  const turns = entry.pages > 1
    ? `<button type="button" data-page="${current - 1}" ${current === 1 ? "disabled" : ""}>Anterior</button>
      <button type="button" data-page="${current + 1}" ${current === entry.pages ? "disabled" : ""}>Siguiente</button>`
    : "";
  el.photos.innerHTML = `<div class="frame"><img src="${src}" alt="Hoja ${current} de la tarea"></div>
    <div class="sheet-foot">
      <span aria-live="polite">${entry.pages > 1 ? `Hoja ${current} de ${entry.pages}` : "1 hoja"}</span>
      ${turns}
      <a href="${src}" target="_blank">Ampliar</a>
    </div>`;
}

function turnTo(page) {
  current = Math.min(Math.max(page, 1), entry.pages);
  drawPhoto();
}

function drawUnclear() {
  const items = (entry.unclear ?? [])
    .map((item) => `<li><button type="button" data-page="${item.page}">Hoja ${item.page}</button> ${escapeHtml(item.note)}</li>`)
    .join("");
  el.unclear.innerHTML = items ? `<div class="cartel to-check"><p class="maker">Para revisar</p><ul>${items}</ul></div>` : "";
}

function drawTopics(ids) {
  const chosen = rooms.filter((room) => ids.includes(room.topic.id));
  el["topic-list"].innerHTML = chosen.length
    ? chosen
        .map((room) => `<a class="doorway" href="${roomLink(room)}">
          <span class="frame">${room.piece ? `<img src="/pieces/${room.piece}.jpg" alt="" loading="lazy">` : ""}</span>
          <span class="doorway-text"><span>Sala ${room.number}</span> ${escapeHtml(room.topic.title)}
            <small>${escapeHtml(refsText(room.topic, course))}</small></span>
        </a>`)
        .join("")
    : `<p>Todavía no cuelga en ninguna.</p>`;
}

function drawTopicPicker() {
  el["topic-picker"].innerHTML = rooms
    .map(
      ({ topic, number }) => `<label>
        <input type="checkbox" value="${topic.id}" ${entry.topics.includes(topic.id) ? "checked" : ""}>
        <span>${number}. ${escapeHtml(topic.title)}</span>
      </label>`,
    )
    .join("");
}

function drawSheet() {
  const written = el.latex.value.trim();
  const failed = entry.status === "error";
  const bare = busy() || (failed && !written);
  el.sheet.classList.toggle("empty-frame", bare);
  el.sheet.classList.toggle("preview", !bare);
  if (busy()) {
    el.sheet.innerHTML = `<p class="state" role="status">Transcribiendo</p><p>La transcripción aparece aquí sola. Puedes cerrar la página y volver después.</p>`;
  } else if (bare) {
    el.sheet.innerHTML = `<p class="state">No se pudo transcribir</p><p>${escapeHtml(entry.error ?? "Algo falló.")}</p>
      <button type="button" data-retry>Reintentar</button>`;
  } else {
    el.sheet.innerHTML = written ? renderLatex(el.latex.value) : `<p class="empty">La hoja está en blanco. Escribe el LaTeX o vuelve a transcribir.</p>`;
  }
}

function openSource(open) {
  el.source.hidden = !open;
  el.panels.classList.toggle("correcting", open);
  el.correct.setAttribute("aria-expanded", open);
  el.correct.textContent = open ? "Cerrar el LaTeX" : "Corregir el LaTeX";
  if (open) el.latex.focus({ preventScroll: true });
}

function drawAll() {
  drawFacts();
  drawUnclear();
  drawTopics(entry.topics);
  drawTopicPicker();
  el.title.value = entry.title;
  fitTitle();
  el.latex.value = entry.latex;
  el.latex.readOnly = busy();
  for (const id of ["correct", "pdf", "download", "retranscribe"]) el[id].disabled = busy();
  drawSheet();
  if (entry.status === "error" && entry.latex.trim()) showMessage(entry.error ?? "Algo falló.", true);
}

async function load() {
  entry = await fetchJson(api);
  drawAll();
  if (busy()) setTimeout(poll, 3000);
}

async function poll() {
  const latest = await fetchJson(api);
  if (latest.status !== entry.status) {
    entry = latest;
    drawAll();
  }
  if (busy()) setTimeout(poll, 3000);
}

async function save() {
  entry = {
    ...entry,
    ...(await fetchJson(api, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title: el.title.value, latex: el.latex.value, topics: selectedTopics() }),
    })),
    latex: el.latex.value,
  };
  unsaved = false;
  el.log.hidden = true;
  drawFacts();
  showMessage("Guardado");
  setTimeout(() => el.message.textContent === "Guardado" && showMessage(""), 2500);
}

async function saveIfNeeded() {
  if (unsaved) await save();
}

async function retranscribe() {
  if (!confirm("Esto reemplaza el LaTeX actual por una transcripción nueva. ¿Seguir?")) return;
  await fetchJson(`${api}/transcribe`, { method: "POST" });
  unsaved = false;
  showMessage("");
  await load();
}

async function buildPdf() {
  const win = window.open("", "_blank");
  el.log.hidden = true;
  showMessage("Compilando…");
  try {
    await saveIfNeeded();
    const response = await fetch(`${api}/pdf`, { method: "POST" });
    if (!response.ok) {
      win?.close();
      const { log } = await response.json();
      el.log.textContent = log;
      el.log.hidden = false;
      el.log.focus();
      showMessage("El LaTeX no compiló. Arriba está lo que dijo el compilador.", true);
      return;
    }
    const url = URL.createObjectURL(await response.blob());
    if (win) win.location = url;
    else location.href = url;
    showMessage("");
  } catch (error) {
    win?.close();
    showMessage(error.message, true);
  }
}

function report(action) {
  return () => action().catch((error) => showMessage(error.message, true));
}

el.latex.addEventListener("input", () => {
  markUnsaved();
  clearTimeout(previewTimer);
  previewTimer = setTimeout(drawSheet, 200);
});

el.title.addEventListener("input", () => {
  el.title.value = el.title.value.replace(/\n/g, " ");
  fitTitle();
  markUnsaved();
});

el.title.addEventListener("keydown", (event) => {
  if (event.key !== "Enter") return;
  event.preventDefault();
  el.title.blur();
});

window.addEventListener("resize", fitTitle);
document.fonts.ready.then(fitTitle);

el.correct.addEventListener("click", () => openSource(el.source.hidden));

el.panels.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-page]");
  if (!button) return;
  const label = button.textContent;
  turnTo(Number(button.dataset.page));
  const again = [...el.photos.querySelectorAll("button:enabled")];
  if (!button.isConnected) (again.find((b) => b.textContent === label) ?? again[0])?.focus();
});

el["topic-picker"].addEventListener("change", () => {
  markUnsaved();
  drawTopics(selectedTopics());
});

el.sheet.addEventListener("click", (event) => {
  if (!event.target.closest("[data-retry]")) return;
  report(async () => {
    await fetchJson(`${api}/transcribe`, { method: "POST" });
    await load();
  })();
});

el.save.addEventListener("click", report(save));
el.retranscribe.addEventListener("click", report(retranscribe));
el.pdf.addEventListener("click", buildPdf);
el.download.addEventListener(
  "click",
  report(async () => {
    await saveIfNeeded();
    location.href = `${api}/tex`;
  }),
);

document.addEventListener("keydown", (event) => {
  if ((event.metaKey || event.ctrlKey) && event.key === "s") {
    event.preventDefault();
    if (!busy()) report(save)();
  }
});

window.addEventListener("beforeunload", (event) => {
  if (unsaved) event.preventDefault();
});

el.wall.dataset.wing = entryId.split("-")[0];

try {
  const [museum, first] = await Promise.all([fetchJson("/api/museum"), fetchJson(api)]);
  course = museum.courses[first.course];
  rooms = museumRooms(museum).filter((room) => room.key === first.course);
  entry = first;
  drawPhoto();
  drawAll();
  if (busy()) setTimeout(poll, 3000);
} catch (error) {
  showMessage(error.message, true);
}
