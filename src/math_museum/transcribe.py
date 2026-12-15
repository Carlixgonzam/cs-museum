import base64
import json
from pathlib import Path

import anthropic

from .courses import COURSES

MODEL = "claude-opus-5-5"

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


def user_content(pages: list[Path], course: str, title: str) -> list[dict]:
    info = COURSES[course]
    blocks: list[dict] = []
    for i, path in enumerate(pages, start=1):
        blocks.append({"type": "text", "text": f"Página {i}"})
        blocks.append({
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": "image/jpeg",
                "data": base64.standard_b64encode(path.read_bytes()).decode(),
            },
        })
    topics = "\n".join(f"- {t['id']}: {t['title']}" for t in info["topics"])
    given = f'La persona la tituló "{title}".' if title else "No le puso título."
    blocks.append({
        "type": "text",
        "text": f"Curso: {info['name']} ({info['code']}). {given}\n\nTemas del curso:\n{topics}",
    })
    return blocks


def transcribe(pages: list[Path], course: str, title: str) -> dict:
    client = anthropic.Anthropic()
    try:
        with client.beta.messages.stream(
            model=MODEL,
            max_tokens=32000,
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            output_config={
                "effort": "high",
                "format": {"type": "json_schema", "schema": output_schema(course)},
            },
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": user_content(pages, course, title)}],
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
    except TypeError as e:
        if "authentication" not in str(e):
            raise
        raise TranscriptionError("Falta la API key. Ponla en ANTHROPIC_API_KEY dentro de .env y reinicia.")

    if response.stop_reason == "refusal":
        raise TranscriptionError("El modelo se negó a transcribir estas páginas.")
    if response.stop_reason == "max_tokens":
        raise TranscriptionError("La transcripción quedó cortada. Prueba subiendo menos páginas a la vez.")

    text = "".join(b.text for b in response.content if b.type == "text")
    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        raise TranscriptionError("La respuesta del modelo no se pudo leer.")

    result["model"] = response.model
    result["usage"] = {
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
    }
    return result
