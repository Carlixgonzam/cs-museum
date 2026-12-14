export { escapeHtml } from "./render.js";

export const STATUS_LABELS = {
  pending: "En cola",
  transcribing: "Transcribiendo",
  ready: "Lista",
  error: "Error",
};

export async function fetchJson(url, options) {
  const response = await fetch(url, options);
  if (!response.ok) {
    let detail = `Error ${response.status}`;
    try {
      detail = (await response.json()).detail ?? detail;
    } catch {}
    throw new Error(detail);
  }
  return response.json();
}

export function formatDate(iso) {
  return new Date(iso).toLocaleDateString("es-CO", { day: "numeric", month: "short", year: "numeric" });
}

export function refsText(topic, course) {
  return topic.refs.map((ref) => (ref.sections ? `${ref.book} ${ref.sections}` : course.books[ref.book])).join(" · ");
}
