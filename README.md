# CS Museum

Nine math and computer science courses, set up as a museum. Each topic is a room with a short
Manim animation and a label saying where the idea comes from. Homework hangs there too: take a
photo, get plain LaTeX back, and check it against the original.

Some pieces can be touched: you can draw walls for A*, rewire an automaton, or drag a point and watch
the derivative draw itself.

You can visit it at https://carlixgonzam.github.io/cs-museum/. The site itself is in Spanish, and the
public version leaves out homework and uploads.

## Running it

```sh
cp .env.example .env
uv run cs-museum
```

Then open http://localhost:8000. To upload from a phone on the same wifi, scan the QR code in the
terminal.

`uv run python -m cs_museum.public --show` writes the version for GitHub Pages into `public/`, without
homework or uploads, and opens it on port 8001.

You only need an API key to transcribe homework. Put a Gemini or Anthropic key in `.env` and set
`TRANSCRIBER` to `gemini` or `claude`. On Gemini's free tier, Google may use your photos to improve
its products. Exporting to PDF needs `latexmk`.

Photos and transcriptions stay in `archive/`, which git ignores.

## Courses

Discrete math, number theory, linear algebra, differential, integral and vector calculus, formal
languages, data structures, and artificial intelligence.

## Changing a room

The animations are in `pieces/`, one file per topic. `pieces/render.sh graphs` renders one of them,
and without a name it renders all of them. It needs `manimgx` and `ffmpeg`.
The ones you can touch are in `src/cs_museum/static/touch/`.

In `src/cs_museum/`, `courses.json` has the topics and readings, `museum.json` the labels, and
`routes.json` the walks that go from one course to another.
