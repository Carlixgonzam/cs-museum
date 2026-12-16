import base64
import json
import os
from pathlib import Path

import anthropic
import httpx

from .courses import COURSES

CLAUDE_MODEL = "claude-opus-5-5"
GEMINI_MODEL = "gemini-4-hydrogen"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
GEMINI_LIMIT = 19_000_000
KEY_NAMES = {"claude": "ANTHROPIC_API_KEY", "gemini": "GEMINI_API_KEY"}

SYSTEM_PROMPT = r"""Transcribes a LaTeX tareas de matemáticas escritas a mano. Recibes las fotos de las páginas en orden.

Fidelidad
- Transcribe lo que está escrito, en el orden en que aparece. No corrijas errores matemáticos, no completes pasos que faltan y no mejores la redacción. Si algo parece un error, transcríbelo tal cual: la persona revisa su propio trabajo después.
- Lo tachado no se transcribe.
- Si no puedes leer algo con seguridad, escribe tu mejor lectura seguida de [?] (dentro de matemáticas, \text{[?]}) y explica la duda en `unclear`, con el número de página.
- Flechas, llaves o notas al margen que conectan partes del texto: intégralas donde corresponden en el flujo del argumento.
- Dibujos y diagramas no se dibujan: deja una línea \textit{[Dibujo: descripción breve]}.

Formato de `latex`
- Solo el cuerpo del documento: sin \documentclass, \usepackage ni \begin{document}.
- Usa únicamente: párrafos separados por una línea en blanco; $...$ para matemáticas en línea; \[...\] o \begin{align*}...\end{align*} para matemáticas en bloque; \section*{...} y \subsection*{...}; \begin{enumerate} y \begin{itemize} con \item o \item[(a)]; \begin{proof}...\end{proof}; \textbf, \emph y \\.
- Las tablas (por ejemplo tablas de verdad) van como \begin{array} dentro de \[...\], con \hline si hace falta.
- Las matrices van con \begin{pmatrix} o \begin{bmatrix}, y los determinantes con \begin{vmatrix}, según los escriba. Una matriz aumentada va como \left(\begin{array}{cc|c}...\end{array}\right), con una c por columna. Las operaciones entre filas van sobre la flecha: \xrightarrow{F_2 - 2F_1}.
- Los vectores van como estén escritos: \vec{v}, \mathbf{v} o \langle 1, 2, 3 \rangle. Las integrales múltiples y sobre curvas cerradas van con \iint, \iiint y \oint; el gradiente, la divergencia y el rotacional con \nabla.
- Las series van con \sum_{n=1}^{\infty} y los límites con \lim_{n \to \infty}. Los límites laterales van con \lim_{x \to a^-} y \lim_{x \to a^+}, y las funciones a trozos con \begin{cases}. La evaluación de una antiderivada va con \Big|_{a}^{b}, o con corchetes si así la escribe. Las derivadas como estén escritas: y', \dot{y} o \frac{dy}{dx}.
- Las gramáticas van con \to y \mid, una regla por línea en align*, y las derivaciones con \Rightarrow. La palabra vacía como esté escrita, \lambda o \varepsilon. Las palabras y letras de un programa van con \mathtt{...} dentro de matemáticas.
- El diagrama de un autómata, de una máquina de Turing o de una red de Petri va como dibujo, y la descripción sí es completa: estados o lugares, cuál es el inicial, cuáles son finales, y cada flecha con su etiqueta. Las tablas de transición van como array.
- Las probabilidades van como estén escritas, P(X \mid Y) o P(+x \mid -y), y las tablas de probabilidad como array. La lógica va con \land, \lor, \neg, \Rightarrow, \Leftrightarrow, \forall, \exists y \models; los nombres de predicados y acciones, con \text{...}.
- Un árbol de búsqueda o de juego, un grafo, una cuadrícula o una red bayesiana va como dibujo con la descripción completa: nodos, aristas con su costo, valores y lo que esté podado o marcado.
- El código va en \[\begin{array}{l}...\end{array}\], una línea del programa por fila, cada una dentro de \texttt{...} y con un \quad antes por cada nivel de sangría: \quad \texttt{return total}. Los nombres, los errores y la sangría quedan como están escritos. Dentro de \texttt van escapados \_, \%, \#, \& y \{ \}.
- Los arreglos, pilas, colas y tablas de hash dibujados como casillas van como array con | y \hline, con los índices en otra fila si están escritos. Las listas encadenadas van con \to entre nodos. Los árboles y montículos van como dibujo con la descripción completa: la raíz, los hijos izquierdo y derecho de cada nodo, y el color si es rojo-negro.
- Nada de colores, cajas, tamaños de letra, \newcommand ni paquetes extra.
- Conjuntos numéricos con \mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}. Máximo común divisor con \operatorname{mcd}. Congruencias como estén escritas: a \equiv b \pmod{n}, o a \equiv_n b si así lo escribe.
- Si la hoja numera ejercicios o puntos, usa \section*{Ejercicio 3} o \section*{Punto 3}, siguiendo la numeración de la hoja. El enunciado, si está copiado, va como un párrafo normal antes de la solución.

Los demás campos
- `title`: el que aparece en la hoja (por ejemplo "Taller 4, punto 2"); si no hay, una descripción de pocas palabras, en español.
- `topics`: entre 0 y 4 temas del curso que el ejercicio trabaja de verdad. Si ninguno encaja, deja la lista vacía.
- `unclear`: en español."""


class TranscriptionError(Exception):
    pass


def output_schema(course: str) -> dict:
    ids = [t["id"] for t in COURSES[course]["topics"]]
    return {
        "type": "object",
        "properties": {
            "title": {"type": "string"},
            "latex": {"type": "string"},
            "topics": {"type": "array", "items": {"type": "string", "enum": ids}},
            "unclear": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {"page": {"type": "integer"}, "note": {"type": "string"}},
                    "required": ["page", "note"],
                    "additionalProperties": False,
                },
            },
        },
        "required": ["title", "latex", "topics", "unclear"],
        "additionalProperties": False,
    }


def provider() -> str:
    return os.environ.get("TRANSCRIBER", "").strip().lower() or "claude"


def encode(path: Path) -> str:
    return base64.standard_b64encode(path.read_bytes()).decode()


def course_note(course: str, title: str) -> str:
    info = COURSES[course]
    topics = "\n".join(f"- {t['id']}: {t['title']}" for t in info["topics"])
    given = f'La persona la tituló "{title}".' if title else "No le puso título."
    return f"Curso: {info['name']} ({info['code']}). {given}\n\nTemas del curso:\n{topics}"


def claude_content(pages: list[Path], note: str) -> list[dict]:
    blocks: list[dict] = []
    for i, path in enumerate(pages, start=1):
        blocks.append({"type": "text", "text": f"Página {i}"})
        blocks.append({
            "type": "image",
            "source": {"type": "base64", "media_type": "image/jpeg", "data": encode(path)},
        })
    return [*blocks, {"type": "text", "text": note}]


def gemini_content(pages: list[Path], note: str) -> list[dict]:
    parts: list[dict] = []
    for i, path in enumerate(pages, start=1):
        parts.append({"type": "text", "text": f"Página {i}"})
        parts.append({"type": "image", "data": encode(path), "mime_type": "image/jpeg"})
    return [*parts, {"type": "text", "text": note}]


def ask_claude(pages: list[Path], course: str, title: str) -> dict:
    client = anthropic.Anthropic()
    try:
        with client.beta.messages.stream(
            model=CLAUDE_MODEL,
            max_tokens=32000,
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            output_config={
                "effort": "high",
                "format": {"type": "json_schema", "schema": output_schema(course)},
            },
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": claude_content(pages, course_note(course, title))}],
        ) as stream:
            response = stream.get_final_message()
    except anthropic.AuthenticationError:
        raise TranscriptionError("La API key no es válida. Revisa ANTHROPIC_API_KEY en .env.")
    except anthropic.PermissionDeniedError:
        raise TranscriptionError("La API key no tiene permiso para usar el modelo.")
    except anthropic.RateLimitError:
        raise TranscriptionError("Se alcanzó el límite de uso de la API. Intenta de nuevo en un rato.")
    except anthropic.APIStatusError as e:
        if "credit balance" in str(e.message):
            raise TranscriptionError(
                "La cuenta de la API no tiene créditos. Cárgalos en console.anthropic.com, en Plans & Billing."
            )
        raise TranscriptionError(f"La API respondió {e.status_code}: {e.message}")
    except anthropic.APIConnectionError:
        raise TranscriptionError("No hay conexión con la API.")

    if response.stop_reason == "refusal":
        raise TranscriptionError("El modelo se negó a transcribir estas páginas.")
    if response.stop_reason == "max_tokens":
        raise TranscriptionError("La transcripción quedó cortada. Prueba subiendo menos páginas a la vez.")
    return {
        "text": "".join(b.text for b in response.content if b.type == "text"),
        "model": response.model,
        "usage": {
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
        },
    }


def gemini_error(response: httpx.Response) -> TranscriptionError:
    try:
        message = response.json()["error"]["message"]
    except (ValueError, KeyError, TypeError):
        message = response.text[:300]
    if response.status_code in (401, 403) or "API key" in message:
        return TranscriptionError("Gemini no aceptó la API key. Revisa GEMINI_API_KEY en .env.")
    if response.status_code == 402:
        return TranscriptionError(
            "El proyecto de Google de esta clave tiene la facturación activada y está sin saldo. "
            "Quítale la facturación para usar el nivel gratis, o recárgalo en aistudio.google.com."
        )
    if response.status_code == 429:
        return TranscriptionError("Se alcanzó el límite gratis de Gemini. Intenta de nuevo en un rato.")
    if response.status_code >= 500:
        return TranscriptionError("Gemini está saturado en este momento. Intenta de nuevo en un rato.")
    return TranscriptionError(f"Gemini respondió {response.status_code}: {message}")


def ask_gemini(pages: list[Path], course: str, title: str) -> dict:
    content = gemini_content(pages, course_note(course, title))
    if sum(len(part.get("data", "")) for part in content) > GEMINI_LIMIT:
        raise TranscriptionError("Las fotos pesan demasiado para una sola petición. Sube menos páginas a la vez.")
    model = os.environ.get("GEMINI_MODEL", "").strip() or GEMINI_MODEL
    try:
        response = httpx.post(
            GEMINI_URL,
            headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"].strip(), "Api-Revision": "2026-05-20"},
            json={
                "model": model,
                "store": False,
                "system_instruction": SYSTEM_PROMPT,
                "input": content,
                "generation_config": {"thinking_level": "high"},
                "response_format": {
                    "type": "text",
                    "mime_type": "application/json",
                    "schema": output_schema(course),
                },
            },
            timeout=httpx.Timeout(600, connect=15),
        )
    except httpx.TimeoutException:
        raise TranscriptionError("Gemini tardó demasiado en responder. Intenta de nuevo.")
    except httpx.HTTPError:
        raise TranscriptionError("No hay conexión con Gemini.")
    if response.status_code != 200:
        raise gemini_error(response)

    body = response.json()
    if body.get("status") == "incomplete":
        raise TranscriptionError("La transcripción quedó cortada. Prueba subiendo menos páginas a la vez.")
    text = "".join(
        part.get("text", "")
        for step in body.get("steps") or []
        if step.get("type") == "model_output"
        for part in step.get("content") or []
        if part.get("type") == "text"
    )
    if not text:
        raise TranscriptionError("Gemini no devolvió ninguna transcripción para estas páginas.")
    usage = body.get("usage") or {}
    return {
        "text": text,
        "model": body.get("model") or model,
        "usage": {
            "input_tokens": usage.get("total_input_tokens", 0),
            "output_tokens": usage.get("total_output_tokens", 0),
        },
    }


PROVIDERS = {"claude": ask_claude, "gemini": ask_gemini}


def setup_problem() -> str | None:
    name = provider()
    if name not in PROVIDERS:
        return f"TRANSCRIBER dice {name}, y solo puede ser claude o gemini. Corrígelo en .env y reinicia."
    key = KEY_NAMES[name]
    if not os.environ.get(key, "").strip():
        return f"Falta la API key. Ponla en {key} dentro de .env y reinicia."
    return None


def transcribe(pages: list[Path], course: str, title: str) -> dict:
    problem = setup_problem()
    if problem:
        raise TranscriptionError(problem)
    answer = PROVIDERS[provider()](pages, course, title)
    try:
        result = json.loads(answer["text"])
    except json.JSONDecodeError:
        raise TranscriptionError("La respuesta del modelo no se pudo leer.")
    return {**result, "model": answer["model"], "usage": answer["usage"]}
