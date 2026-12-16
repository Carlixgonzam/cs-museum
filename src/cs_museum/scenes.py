import ast
import json
import os
import re
import shutil
import subprocess
import threading
from datetime import datetime
from pathlib import Path

import anthropic
import httpx

from .courses import COURSES, MUSEUM

ROOT = Path(__file__).resolve().parents[2]
PIECES = ROOT / "pieces"
VIDEO = PIECES / "video"
DRAFTS = PIECES / "drafts"
MANIMGX = shutil.which("manimgx") or str(Path.home() / ".local" / "bin" / "manimgx")
CLAUDE_MODEL = "claude-opus-5-5"
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
EXAMPLES = ["euclid.py", "clock.py"]
ALLOWED_IMPORTS = {"manimgx", "style", "math", "numpy", "itertools", "functools", "random", "fractions"}
BLOCKED_NAMES = {
    "open", "exec", "eval", "compile", "__import__", "globals", "locals",
    "getattr", "setattr", "delattr", "vars", "input", "breakpoint", "exit", "quit",
}
BLOCKED_ATTRIBUTES = {"load", "save", "savez", "savetxt", "loadtxt", "genfromtxt", "fromfile", "tofile", "memmap", "config"}

SYSTEM_PROMPT = """Escribes escenas de ManimGX para un museo de matemáticas y computación. Cada sala del museo es un tema de un curso universitario y tiene una pieza: una animación corta, en bucle, que se ve en silencio al lado de una cédula de museo.

Qué hace buena una pieza
- Una sola idea, mostrada y no contada. La animación tiene que hacer visible por qué algo es cierto o cómo funciona, con un ejemplo concreto y números pequeños (no un resumen de definiciones).
- Entre 20 y 45 segundos. Ritmo tranquilo: deja que cada paso se vea antes del siguiente (self.wait entre pasos).
- Poco texto en pantalla, en español, frases cortas. Las fórmulas con tex(...), el texto con words(...).
- Termina en un cuadro final que resume la idea, porque el video se repite en bucle.

ManimGX
- Es la API de Manim Community: `import manimgx as m` y luego m.Square, m.MathTex, m.Write, m.Transform, m.VGroup, m.UP, m.RIGHT, etc.
- `from style import ...` trae el fondo negro, la paleta (INK, MUTED, DIM, BLUE, DEEP, TEAL, GREEN, AMBER, ORANGE, RED, PURPLE, RAINBOW) y los atajos tex(*partes, size, color) y words(texto, size, color). Usa solo esos colores.
- El cuadro mide 14.2 de ancho por 8 de alto, centrado en el origen. Todo tiene que quedar adentro, con margen. El texto no puede quedar encima de otro texto ni de líneas o rellenos.
- Tamaños: size entre 24 y 60 para que se lea. Nada de texto diminuto.
- words() acepta tildes y ñ; las fórmulas van en modo matemático de LaTeX.

Reglas del código
- Un solo archivo con una sola clase: `class Room(Piece):`. Toda la animación va dentro de su método construct, con self.play y self.wait. No crees otras escenas ni llames construct a mano.
- Solo puedes importar manimgx, style, math, numpy, itertools, functools, random y fractions. Nada de archivos, red, sistema operativo, sonido ni imágenes externas.
- Sin comentarios ni docstrings. Nombres de variables simples, en inglés.

Esqueleto
```python
import manimgx as m
from style import Piece, tex, words, INK, MUTED, AMBER, BLUE


class Room(Piece):
    def construct(self):
        title = words("Una frase corta", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        self.wait(1)
```

Respuesta
- Primero una línea que diga en qué consiste la idea visual. Después el archivo completo en un solo bloque ```python.
- Si te mando errores o problemas de diseño de una versión anterior, corrígelos y manda otra vez el archivo completo."""


class SceneError(Exception):
    pass


def example_files() -> str:
    parts = [f"### style.py\n```python\n{(PIECES / 'style.py').read_text()}```"]
    for name in EXAMPLES:
        parts.append(f"### {name}\n```python\n{(PIECES / name).read_text()}```")
    return "\n\n".join(parts)


def brief(course: str, topic_id: str) -> str:
    info = COURSES[course]
    topic = next(t for t in info["topics"] if t["id"] == topic_id)
    exhibit = MUSEUM.get(topic_id, {})
    refs = "; ".join(
        f"{info['books'].get(r['book'], r['book'])}, {r['sections']}" if r.get("sections") else info["books"].get(r["book"], r["book"])
        for r in topic["refs"]
    )
    lines = [
        f"Curso: {info['code']} {info['name']}",
        f"Sala: {topic['title']}",
        f"Cédula: {exhibit.get('text', '')}",
    ]
    if exhibit.get("origin"):
        lines.append(f"Origen: {exhibit['origin']}, {exhibit.get('date', '')}")
    if refs:
        lines.append(f"Bibliografía: {refs}")
    return (
        "Estas son piezas que ya están en el museo. Úsalas como referencia de estilo, ritmo y uso de la API; "
        "no copies su idea.\n\n"
        f"{example_files()}\n\n"
        "Escribe la pieza para esta sala:\n" + "\n".join(lines)
    )


def extract_code(reply: str) -> str:
    blocks = re.findall(r"```(?:python)?\s*\n(.*?)```", reply, re.DOTALL)
    if not blocks:
        raise SceneError("La respuesta no traía un bloque ```python con el archivo.")
    return max(blocks, key=len).strip() + "\n"


def code_problem(code: str) -> str | None:
    try:
        tree = ast.parse(code)
    except SyntaxError as error:
        return f"SyntaxError en la línea {error.lineno}: {error.msg}"
    for node in ast.walk(tree):
        modules = []
        if isinstance(node, ast.Import):
            modules = [alias.name.split(".")[0] for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules = [(node.module or "").split(".")[0]]
        for module in modules:
            if module not in ALLOWED_IMPORTS:
                return f"No se permite importar {module}. Solo: {', '.join(sorted(ALLOWED_IMPORTS))}."
        if isinstance(node, ast.Name) and node.id in BLOCKED_NAMES:
            return f"No se permite usar {node.id}."
        if isinstance(node, ast.Attribute) and (node.attr.startswith("__") or node.attr in BLOCKED_ATTRIBUTES):
            return f"No se permite usar {node.attr}."
    scenes = [
        node.name
        for node in tree.body
        if isinstance(node, ast.ClassDef)
        and any(isinstance(base, ast.Name) and (base.id == "Piece" or "Scene" in base.id) for base in node.bases)
    ]
    if scenes != ["Room"]:
        return (
            "Tiene que haber una sola escena, class Room(Piece), con toda la animación dentro de su "
            "método construct. No crees otras escenas ni llames construct a mano."
        )
    return None


def run(args: list[str], folder: Path, timeout: int) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(args, cwd=folder, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise SceneError(f"{args[1]} tardó más de {timeout} s.")


def tail(text: str, lines: int = 40) -> str:
    return "\n".join(text.strip().splitlines()[-lines:])


HINTS = {
    "texts overlap": "Dos textos quedan uno encima del otro: saca el anterior con FadeOut antes de escribir el nuevo, o ubica el nuevo con .next_to(otro, m.DOWN, buff=0.5).",
    "past the": "Algo se sale del cuadro: achícalo con .scale(...) o .set(width=12), o acércalo al centro.",
    "over text": "Una línea o un relleno pasa por encima de un texto: mueve el texto con .next_to(...) lejos de esa figura.",
    "small": "Un texto es demasiado pequeño: usa size de al menos 24.",
}


def layout_feedback(output: str) -> str:
    problems = [line.strip() for line in output.split("layout:", 1)[-1].splitlines()[1:] if line.strip().startswith("[")]
    hints = [hint for key, hint in HINTS.items() if any(key in line for line in problems)]
    return "manimgx inspect encontró estos problemas de diseño:\n" + "\n".join(problems + [""] + hints)


def check_scene(folder: Path) -> str | None:
    result = run([MANIMGX, "inspect", "scene.py", "Room", "-o", "storyboard.png"], folder, 240)
    output = (result.stdout + "\n" + result.stderr).strip()
    if result.returncode != 0 and "layout:" not in output:
        return "El archivo falló al ejecutarse:\n" + tail(output)
    if result.returncode != 0:
        return layout_feedback(output)
    match = re.search(r"Room, ([\d.]+) s", output)
    if match and float(match.group(1)) == 0:
        return "La escena dura 0 s: Room.construct no llama a self.play ni a self.wait."
    if match and not 15 <= float(match.group(1)) <= 60:
        return f"La escena dura {match.group(1)} s; tiene que durar entre 20 y 45 s."
    return None


def render(folder: Path) -> None:
    result = run(
        [MANIMGX, "render", "scene.py", "Room", "-o", "preview.mp4", "-r", "1920x1080", "--fps", "30", "--crf", "26"],
        folder,
        600,
    )
    if result.returncode != 0 or not (folder / "preview.mp4").exists():
        raise SceneError("No se pudo renderizar:\n" + tail(result.stdout + result.stderr, 15))
    poster = run(
        ["ffmpeg", "-loglevel", "error", "-y", "-i", "preview.mp4", "-update", "1", "-pix_fmt", "yuvj420p", "-q:v", "3", "preview.jpg"],
        folder,
        120,
    )
    if poster.returncode != 0:
        raise SceneError("No se pudo sacar el póster del video.")


def claude_error(error: Exception) -> str:
    if isinstance(error, anthropic.AuthenticationError):
        return "La API key no es válida. Revisa ANTHROPIC_API_KEY en .env."
    if isinstance(error, anthropic.RateLimitError):
        return "Se alcanzó el límite de uso de la API. Intenta de nuevo en un rato."
    if isinstance(error, anthropic.APIStatusError) and "credit balance" in str(error.message):
        return "La cuenta de la API no tiene créditos. Cárgalos en console.anthropic.com, en Plans & Billing, o usa SCENE_MODEL=ollama."
    if isinstance(error, anthropic.APIStatusError):
        return f"La API respondió {error.status_code}: {error.message}"
    if isinstance(error, anthropic.APIConnectionError):
        return "No hay conexión con la API."
    return str(error)


class Claude:
    attempts = 4

    def __init__(self):
        self.name = "Claude Opus 5.5"
        self.messages = []

    def ask(self, text: str) -> str:
        self.messages.append({"role": "user", "content": text})
        try:
            client = anthropic.Anthropic()
            with client.beta.messages.stream(
                model=CLAUDE_MODEL,
                max_tokens=32000,
                betas=["server-side-fallback-2026-07-01"],
                fallbacks="default",
                output_config={"effort": "high"},
                system=SYSTEM_PROMPT,
                messages=self.messages,
            ) as stream:
                response = stream.get_final_message()
        except anthropic.APIError as error:
            raise SceneError(claude_error(error))
        except TypeError as error:
            if "authentication" not in str(error):
                raise
            raise SceneError("Falta la API key. Ponla en ANTHROPIC_API_KEY dentro de .env, o usa SCENE_MODEL=ollama.")
        if response.stop_reason == "refusal":
            raise SceneError("El modelo se negó a escribir esta escena.")
        if response.stop_reason == "max_tokens":
            raise SceneError("La respuesta quedó cortada.")
        self.messages.append({"role": "assistant", "content": response.content})
        return "".join(block.text for block in response.content if block.type == "text")


class Ollama:
    attempts = 6

    def __init__(self, model: str):
        self.model = model
        self.name = f"{model} (local, con Ollama)"
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def ask(self, text: str) -> str:
        self.messages.append({"role": "user", "content": text})
        try:
            response = httpx.post(
                f"{OLLAMA_HOST}/api/chat",
                json={
                    "model": self.model,
                    "messages": self.messages,
                    "stream": False,
                    "options": {"num_ctx": 16384, "num_predict": 4000, "temperature": 0.2, "repeat_penalty": 1.1},
                },
                timeout=1200,
            )
        except httpx.ConnectError:
            raise SceneError("Ollama no está corriendo. Ábrelo, o corre `ollama serve` en otra terminal.")
        except httpx.TimeoutException:
            raise SceneError("El modelo local tardó más de 20 minutos en responder.")
        if response.status_code == 404:
            raise SceneError(f"Falta el modelo. Descárgalo con `ollama pull {self.model}`.")
        if response.status_code != 200:
            raise SceneError(f"Ollama respondió {response.status_code}: {response.text[:300]}")
        reply = response.json()["message"]["content"]
        self.messages.append({"role": "assistant", "content": reply})
        return reply


def scene_model():
    choice = os.environ.get("SCENE_MODEL", "claude").strip()
    if choice.startswith("ollama"):
        _, _, model = choice.partition(":")
        return Ollama(model or "qwen2.5-coder:7b")
    return Claude()


def model_name() -> str:
    return scene_model().name


building: set[str] = set()
lock = threading.Lock()


def draft_dir(topic_id: str) -> Path:
    return DRAFTS / topic_id


def read_status(topic_id: str) -> dict | None:
    path = draft_dir(topic_id) / "status.json"
    if not path.exists():
        return None
    status = json.loads(path.read_text(encoding="utf-8"))
    if status["status"] == "building" and topic_id not in building:
        status.update(status="error", error="El montaje se interrumpió cuando se apagó el servidor.")
    return status


def write_status(topic_id: str, **changes) -> dict:
    path = draft_dir(topic_id) / "status.json"
    status = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    status.update(changes)
    path.write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
    return status


def start(course: str, topic_id: str) -> dict:
    with lock:
        if topic_id in building:
            raise SceneError("Esta sala ya se está montando.")
        building.add(topic_id)
    folder = draft_dir(topic_id)
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    shutil.copy(PIECES / "style.py", folder / "style.py")
    model = scene_model()
    status = write_status(
        topic_id,
        status="building",
        course=course,
        model=model.name,
        attempt=0,
        attempts=model.attempts,
        step="Escribiendo la escena",
        started=datetime.now().isoformat(timespec="seconds"),
    )
    threading.Thread(target=build, args=(model, course, topic_id), daemon=True).start()
    return status


def build(model, course: str, topic_id: str) -> None:
    folder = draft_dir(topic_id)
    request = brief(course, topic_id)
    problem = None
    try:
        for attempt in range(1, model.attempts + 1):
            write_status(topic_id, attempt=attempt, step="Escribiendo la escena")
            reply = model.ask(request)
            try:
                code = extract_code(reply)
            except SceneError as error:
                problem = str(error)
            else:
                (folder / "scene.py").write_text(code, encoding="utf-8")
                problem = code_problem(code)
                if not problem:
                    write_status(topic_id, step="Revisando el diseño")
                    problem = check_scene(folder)
            if not problem:
                write_status(topic_id, step="Renderizando")
                render(folder)
                write_status(topic_id, status="ready", step="", idea=reply.split("```")[0].strip()[:400])
                return
            write_status(topic_id, problem=problem)
            request = f"Esta versión tiene problemas:\n\n{problem}\n\nCorrígelos y manda el archivo completo."
        write_status(topic_id, status="error", error=f"No quedó bien después de {model.attempts} intentos. Último problema:\n{problem}")
    except SceneError as error:
        write_status(topic_id, status="error", error=str(error))
    except Exception as error:
        write_status(topic_id, status="error", error=f"Falló el montaje: {error}")
    finally:
        building.discard(topic_id)


def publish(topic_id: str) -> None:
    folder = draft_dir(topic_id)
    status = read_status(topic_id)
    if not status or status["status"] != "ready":
        raise SceneError("No hay un borrador listo para publicar.")
    VIDEO.mkdir(parents=True, exist_ok=True)
    shutil.copy(folder / "scene.py", PIECES / f"{topic_id}.py")
    shutil.copy(folder / "preview.mp4", VIDEO / f"{topic_id}.mp4")
    shutil.copy(folder / "preview.jpg", VIDEO / f"{topic_id}.jpg")
    shutil.rmtree(folder)


def discard(topic_id: str) -> None:
    if topic_id in building:
        raise SceneError("Espera a que termine el intento en curso.")
    shutil.rmtree(draft_dir(topic_id), ignore_errors=True)
