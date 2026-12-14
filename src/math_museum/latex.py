import shutil
import subprocess
import tempfile
from pathlib import Path

PREAMBLE = r"""\documentclass[11pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[spanish,es-noshorthands]{babel}
\usepackage{amsmath, amssymb, amsthm}
\usepackage[margin=2.5cm]{geometry}

\newcommand{\N}{\mathbb{N}}
\newcommand{\Z}{\mathbb{Z}}
\newcommand{\Q}{\mathbb{Q}}
\newcommand{\R}{\mathbb{R}}
\DeclareMathOperator{\mcd}{mcd}
\DeclareMathOperator{\mcm}{mcm}
"""

SPECIAL_CHARS = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
                 "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\^{}"}


def escape(text: str) -> str:
    return "".join(SPECIAL_CHARS.get(c, c) for c in text)


def document(title: str, body: str) -> str:
    return (
        PREAMBLE
        + f"\n\\title{{{escape(title)}}}\n\\date{{}}\n\n\\begin{{document}}\n\\maketitle\n\n"
        + body.strip()
        + "\n\n\\end{document}\n"
    )


def find_latexmk() -> str | None:
    found = shutil.which("latexmk")
    if found:
        return found
    mactex = Path("/Library/TeX/texbin/latexmk")
    return str(mactex) if mactex.exists() else None


def compile_pdf(title: str, body: str) -> tuple[bytes | None, str]:
    latexmk = find_latexmk()
    if latexmk is None:
        return None, "No encontré latexmk. Instala MacTeX o BasicTeX."
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "main.tex").write_text(document(title, body), encoding="utf-8")
        try:
            result = subprocess.run(
                [latexmk, "-pdf", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                cwd=tmp, capture_output=True, text=True, timeout=90,
            )
        except subprocess.TimeoutExpired:
            return None, "La compilación tardó demasiado."
        pdf = Path(tmp) / "main.pdf"
        if result.returncode == 0 and pdf.exists():
            return pdf.read_bytes(), ""
        log_file = Path(tmp) / "main.log"
        log = log_file.read_text(encoding="utf-8", errors="replace") if log_file.exists() else result.stdout
        lines = log.splitlines()
        first_error = next((i for i, line in enumerate(lines) if line.startswith("!")), None)
        if first_error is not None:
            return None, "\n".join(lines[first_error:first_error + 12])
        return None, "\n".join(lines[-30:])
