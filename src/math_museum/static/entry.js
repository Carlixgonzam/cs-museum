import { STATUS_LABELS, escapeHtml, fetchJson, formatDate, refsText } from "./common.js";
import { renderLatex } from "./render.js";

const entryId = location.pathname.split("/").pop();
const api = `/api/entries/${entryId}`;

const el = Object.fromEntries(
  ["number", "title", "facts", "photos", "notice", "unclear", "preview", "latex", "topic-list", "topic-picker",
    "save", "download", "pdf", "retranscribe", "message", "log"].map((id) => [id, document.getElementById(id)]),
);

let entry;
let course;
let unsaved = false;
let previewTimer;

const busy = () => entry.status === "pending" || entry.status === "transcribing";

function showMessage(text, isError = false) {
  el.message.textContent = text;
  el.message.classList.toggle("error", isError);
}

function markUnsaved() {
  unsaved = true;
  showMessage("Cambios sin guardar");
}

function selectedTopics() {
  return [...el["topic-picker"].querySelectorAll("input:checked")].map((input) => input.value);
}

function drawFacts() {
  el.number.textContent = `Nº ${entry.id}`;
  el.facts.innerHTML = `${escapeHtml(course.name)} · ${formatDate(entry.created)} ·
    <span class="status status-${entry.status}">${STATUS_LABELS[entry.status]}</span>`;
  document.title = `${entry.title || entry.id} · Museo de matemáticas`;
}

function drawPhotos() {
  el.photos.innerHTML = Array.from({ length: entry.pages }, (_, i) => {
    const src = `${api}/pages/${String(i + 1).padStart(2, "0")}.jpg`;
    return `<figure>
      <a href="${src}" target="_blank"><img src="${src}" alt="Página ${i + 1}" loading="lazy"></a>
      <figcaption>p. ${i + 1}</figcaption>
    </figure>`;
  }).join("");
}

function drawNotice() {
  if (busy()) {
    el.notice.innerHTML = `<p class="notice">Transcribiendo. Suele tardar uno o dos minutos; esta página se actualiza sola.</p>`;
  } else if (entry.status === "error") {
    el.notice.innerHTML = `<div class="notice error">${escapeHtml(entry.error ?? "Algo falló.")}
      <br><button class="button" type="button" data-retry>Reintentar</button></div>`;
  } else {
    el.notice.innerHTML = "";
  }
}

function drawUnclear() {
  if (!entry.unclear?.length) {
    el.unclear.innerHTML = "";
    return;
  }
  const items = entry.unclear
    .map((item) => `<li><span class="number">p. ${item.page}</span>${escapeHtml(item.note)}</li>`)
    .join("");
  el.unclear.innerHTML = `<p class="section-label">Para revisar</p><ul class="unclear">${items}</ul>`;
}

function drawTopics(ids) {
  const chosen = course.topics.filter((topic) => ids.includes(topic.id));
  el["topic-list"].innerHTML = chosen.length
    ? chosen
        .map((topic) => `<li><a href="/room/${entry.course}/${topic.id}">${escapeHtml(topic.title)}</a><span class="refs">${escapeHtml(refsText(topic, course))}</span></li>`)
        .join("")
    : `<li class="empty">Sin temas asignados.</li>`;
}

function drawTopicPicker() {
  el["topic-picker"].innerHTML = course.topics
    .map(
      (topic) => `<label>
        <span class="week">sem. ${topic.week}</span>
        <input type="checkbox" value="${topic.id}" ${entry.topics.includes(topic.id) ? "checked" : ""}>
        <span>${escapeHtml(topic.title)}</span>
      </label>`,
    )
    .join("");
}

function drawPreview() {
  el.preview.innerHTML = el.latex.value.trim()
    ? renderLatex(el.latex.value)
    : `<p class="empty">${busy() ? "Esperando la transcripción…" : "Vacío."}</p>`;
}

function drawAll() {
  drawFacts();
  drawNotice();
  drawUnclear();
  drawTopics(entry.topics);
  drawTopicPicker();
  el.title.value = entry.title;
  el.latex.value = entry.latex;
  el.latex.readOnly = busy();
  for (const id of ["save", "pdf", "retranscribe"]) el[id].disabled = busy();
  drawPreview();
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
  drawFacts();
  showMessage("Guardado");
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
      showMessage("No compiló", true);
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
  previewTimer = setTimeout(drawPreview, 200);
});

el.title.addEventListener("input", markUnsaved);

el["topic-picker"].addEventListener("change", () => {
  markUnsaved();
  drawTopics(selectedTopics());
});

el.notice.addEventListener("click", (event) => {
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

try {
  const [courses, first] = await Promise.all([fetchJson("/api/courses"), fetchJson(api)]);
  course = courses[first.course];
  entry = first;
  drawPhotos();
  drawAll();
  if (busy()) setTimeout(poll, 3000);
} catch (error) {
  showMessage(error.message, true);
}
