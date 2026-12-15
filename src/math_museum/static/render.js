const MACROS = {
  "\\N": "\\mathbb{N}",
  "\\Z": "\\mathbb{Z}",
  "\\Q": "\\mathbb{Q}",
  "\\R": "\\mathbb{R}",
  "\\mcd": "\\operatorname{mcd}",
  "\\mcm": "\\operatorname{mcm}",
};

const INLINE_TAGS = { textbf: "strong", emph: "em", textit: "em", underline: "u" };

export function escapeHtml(text) {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function math(tex, displayMode) {
  return katex.renderToString(tex, { displayMode, throwOnError: false, macros: { ...MACROS } });
}

function stripComments(text) {
  return text.replace(/(^|[^\\])%.*$/gm, "$1");
}

function escapeRegex(text) {
  return text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function findEnd(text, name, from) {
  const pattern = new RegExp(`\\\\(begin|end)\\{${escapeRegex(name)}\\}`, "g");
  pattern.lastIndex = from;
  let depth = 1;
  let match;
  while ((match = pattern.exec(text))) {
    depth += match[1] === "begin" ? 1 : -1;
    if (depth === 0) return { bodyEnd: match.index, after: pattern.lastIndex };
  }
  return { bodyEnd: text.length, after: text.length };
}

function closingBrace(text, open) {
  let depth = 0;
  for (let i = open; i < text.length; i++) {
    if (text[i] === "\\") {
      i++;
    } else if (text[i] === "{") {
      depth++;
    } else if (text[i] === "}") {
      depth--;
      if (depth === 0) return i;
    }
  }
  return text.length;
}

function splitItems(body) {
  const pattern = /\\begin\{[^}]+\}|\\end\{[^}]+\}|\\item(?:\s*\[([^\]]*)\])?/g;
  const items = [];
  let depth = 0;
  let current = null;
  let match;
  while ((match = pattern.exec(body))) {
    if (match[0].startsWith("\\begin")) {
      depth++;
    } else if (match[0].startsWith("\\end")) {
      depth--;
    } else if (depth === 0) {
      if (current) current.content = body.slice(current.start, match.index);
      current = { label: match[1] ?? null, start: pattern.lastIndex };
      items.push(current);
    }
  }
  if (current) current.content = body.slice(current.start);
  return items;
}

function inline(text) {
  let html = escapeHtml(text);
  let previous;
  do {
    previous = html;
    html = html.replace(/\\(textbf|emph|textit|underline)\{([^{}]*)\}/g, (_, command, inner) => {
      const tag = INLINE_TAGS[command];
      return `<${tag}>${inner}</${tag}>`;
    });
  } while (html !== previous);

  return html
    .replace(/\\\\(\[[^\]]*\])?/g, "<br>")
    .replace(/\\(newline|par)\b/g, "<br>")
    .replace(/\\vspace\*?\{[^}]*\}/g, "")
    .replace(/\\(noindent|medskip|smallskip|bigskip|hfill)\b\s*/g, "")
    .replace(/\\q?quad\b/g, " ")
    .replace(/~/g, "&nbsp;")
    .replace(/\\(%|#|_|\{|\}|\$)/g, "$1")
    .replace(/\\&amp;/g, "&amp;")
    .replace(/``/g, "“")
    .replace(/''/g, "”")
    .replace(/---/g, "—")
    .replace(/--/g, "–")
    .replace(/\[\?\]/g, "<mark>[?]</mark>")
    .replace(/\\[a-zA-Z]+\*?(\{[^{}]*\})?/g, (raw) => `<code class="raw">${raw}</code>`);
}

function paragraphs(text) {
  return text
    .split(/\n\s*\n/)
    .map((p) => p.trim())
    .filter(Boolean)
    .map((p) => `<p>${inline(p)}</p>`)
    .join("");
}

function renderList(name, body) {
  const items = splitItems(body.replace(/^\s*\[[^\]]*\]/, ""));
  const tag = name === "enumerate" ? "ol" : "ul";
  const rows = items.map(({ label, content }) => {
    if (label === null) return `<li>${renderBlocks(content)}</li>`;
    return `<li class="labeled"><span class="item-label">${inline(label)}</span>${renderBlocks(content)}</li>`;
  });
  return `<${tag}>${rows.join("")}</${tag}>`;
}

function renderEnvironment(name, body) {
  if (name === "enumerate" || name === "itemize") return renderList(name, body);
  if (name === "proof") {
    const titled = body.match(/^\s*\[([^\]]*)\]/);
    const label = titled ? titled[1] : "Demostración";
    const rest = titled ? body.slice(titled[0].length) : body;
    return `<div class="proof">${renderBlocks(`\\textit{${label}.} ${rest.trimStart()}`)}</div>`;
  }
  if (name === "center") return `<div class="center">${renderBlocks(body)}</div>`;
  return `<div class="env"><span class="env-name">${escapeHtml(name)}</span>${renderBlocks(body)}</div>`;
}

function renderBlocks(text) {
  const start = /\\begin\{([a-zA-Z*]+)\}|\\(section|subsection)\*?\{/;
  let html = "";
  let rest = text;
  for (;;) {
    const match = start.exec(rest);
    if (!match) return html + paragraphs(rest);
    html += paragraphs(rest.slice(0, match.index));
    if (match[1]) {
      const bodyStart = match.index + match[0].length;
      const end = findEnd(rest, match[1], bodyStart);
      html += renderEnvironment(match[1], rest.slice(bodyStart, end.bodyEnd));
      rest = rest.slice(end.after);
    } else {
      const open = match.index + match[0].length - 1;
      const close = closingBrace(rest, open);
      const tag = match[2] === "section" ? "h3" : "h4";
      html += `<${tag}>${inline(rest.slice(open + 1, close))}</${tag}>`;
      rest = rest.slice(close + 1);
    }
  }
}

export function renderLatex(source) {
  const held = [];
  const hold = (html) => `\u0000${held.push(html) - 1}\u0000`;

  let text = stripComments(source);
  text = text.replace(/\\begin\{(align\*?|equation\*?|gather\*?|multline\*?)\}[\s\S]*?\\end\{\1\}/g, (m) =>
    hold(math(m, true)),
  );
  text = text.replace(/\\\\\[[^\]]*\]/g, "\\\\");
  text = text.replace(/\\\[([\s\S]*?)\\\]/g, (_, m) => hold(math(m, true)));
  text = text.replace(/\$\$([\s\S]*?)\$\$/g, (_, m) => hold(math(m, true)));
  text = text.replace(/\\\(([\s\S]*?)\\\)/g, (_, m) => hold(math(m, false)));
  text = text.replace(/(^|[^\\])\$((?:\\.|[^$\\])+)\$/g, (_, before, m) => before + hold(math(m, false)));

  return renderBlocks(text).replace(/\u0000(\d+)\u0000([.,;:)?]?)/g, (_, i, mark) => {
    const formula = held[Number(i)];
    return mark && !formula.includes("katex-display") ? `<span class="with-mark">${formula}${mark}</span>` : formula + mark;
  });
}
