# math-museum

Fotos de tareas de matemáticas escritas a mano → LaTeX sin estilos, revisado al lado de la foto.
Cada tema del programa es una sala de un museo, con una animación hecha en Manim y las tareas
de ese tema colgadas en la pared.

Cursos: MATE-1102 Matemática Estructural, MATE-1103 Teoría de Números, MATE-1105 Álgebra Lineal,
ISIS-1106 Lenguajes y Máquinas, MATE-1203 Cálculo Diferencial, MATE-1207 Cálculo Vectorial,
MATE-1214 Cálculo Integral con Ecuaciones Diferenciales, ISIS-1225 Estructuras de Datos y Algoritmos
e ISIS-1611 Inteligencia Artificial. Los temas y las secciones de los libros salen de los programas
de cada curso (`src/math_museum/courses.json`).

## Uso

```sh
cp .env.example .env    # y poner GEMINI_API_KEY o ANTHROPIC_API_KEY
uv run math-museum
```

La terminal muestra un QR. Con el celular en la misma red wifi, se abre el QR y queda
guardado el acceso en ese navegador. Desde el computador basta `http://localhost:8000`.

Para compilar el PDF hace falta `latexmk` (MacTeX o BasicTeX).

## Quién transcribe

Se escoge con `TRANSCRIBER` en `.env`, y hay que reiniciar después de cambiarlo:

- `gemini`: `gemini-4-hydrogen`, con `GEMINI_API_KEY`. Tiene un nivel gratis, con límite de uso;
  ahí Google puede usar las fotos para mejorar sus productos. `GEMINI_MODEL` cambia el modelo.
  El nivel gratis solo funciona si el proyecto de Google no tiene facturación activada.
- vacío o `claude`: Claude Opus 5.5, con los créditos de `ANTHROPIC_API_KEY`.

## Dónde quedan las tareas

`archive/<curso>-<número>/`: las páginas en `pages/`, la transcripción en
`transcription.tex` y el resto en `meta.json`. La carpeta está fuera de git.

## El museo

`/plan` es el plano: una sala por tema, en el orden del semestre. Las cédulas (origen, fecha y
texto de cada sala) están en `src/math_museum/museum.json`; ahí también se dice qué animación
va en cada sala. Las salas sin animación aparecen "en montaje".

Las animaciones están en `pieces/` y se hacen con `manimgx`:

```sh
pieces/render.sh          # todas
pieces/render.sh crt      # solo una
```

Cada una queda en `pieces/video/` como `.mp4`, con su póster `.jpg`.

## Montar una sala

Las salas en montaje tienen el botón "Montar sala". Un modelo escribe la escena con la cédula de la
sala y dos piezas como ejemplo, `manimgx inspect` la revisa y, si algo falla, el error vuelve al
modelo (hasta 4 intentos). El borrador queda en `pieces/drafts/` hasta que se cuelga o se descarta;
al colgarlo pasa a `pieces/<tema>.py` y `pieces/video/<tema>.mp4`.

El modelo se escoge con `SCENE_MODEL` en `.env`:

- vacío o `claude`: Claude Opus 5.5, con los créditos de `ANTHROPIC_API_KEY`.
- `ollama` o `ollama:<modelo>`: un modelo local con [Ollama](https://ollama.com), gratis y sin
  cuenta. Por defecto `qwen2.5-coder:7b` (`ollama pull qwen2.5-coder:7b`).

Antes de ejecutar una escena se revisa el código: solo puede importar `manimgx`, `style` y módulos
de matemáticas, y no puede abrir archivos ni ejecutar comandos. Es un filtro, no un aislamiento
completo: revisa el borrador antes de colgarlo.
