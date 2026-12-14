# math-museum

Fotos de tareas de matemáticas escritas a mano → LaTeX sin estilos, revisado al lado de la foto.

Cursos: MATE-1102 Matemática Estructural y MATE-1103 Teoría de Números. Los temas y las
secciones de los libros salen de los programas de cada curso (`src/math_museum/courses.json`).

## Uso

```sh
cp .env.example .env    # y poner ANTHROPIC_API_KEY
uv run math-museum
```

La terminal muestra un QR. Con el celular en la misma red wifi, se abre el QR y queda
guardado el acceso en ese navegador. Desde el computador basta `http://localhost:8000`.

Para compilar el PDF hace falta `latexmk` (MacTeX o BasicTeX).

## Dónde quedan las tareas

`archive/<curso>-<número>/`: las páginas en `pages/`, la transcripción en
`transcription.tex` y el resto en `meta.json`. La carpeta está fuera de git.
