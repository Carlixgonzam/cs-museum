import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

POINTS = {1: (-4.4, 1.0), 2: (-2.4, 1.0), 3: (-3.4, -0.7), 4: (-0.6, -0.7)}
LOOPS = {1: "LEFT", 2: "RIGHT", 3: "DOWN", 4: "RIGHT"}
NAMES = {1: "UP", 2: "UP", 3: "LEFT", 4: "UP"}
PAIRS = [(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)]


def where(k):
    x, y = POINTS[k]
    return [x, y, 0]


class Room(Piece):
    def construct(self):
        title = words("Una relación: flechas entre los elementos", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        dots = {k: m.Dot(where(k), radius=0.12, color=INK) for k in POINTS}
        names = m.VGroup(*[tex(str(k), size=32, color=MUTED).next_to(dots[k], getattr(m, NAMES[k]), buff=0.2) for k in POINTS])
        self.play(m.FadeIn(title))
        self.play(*[m.FadeIn(d) for d in dots.values()], m.FadeIn(names))
        self.wait(1)

        loops = m.VGroup(*[
            m.Circle(radius=0.28, color=BLUE, stroke_width=3).move_to(where(k)).shift(getattr(m, LOOPS[k]) * 0.3)
            for k in POINTS
        ])
        reflexive = words("reflexiva: cada uno consigo mismo", size=30, color=BLUE).move_to([3.4, 1.6, 0])
        self.play(m.Create(loops), m.FadeIn(reflexive))
        self.wait(1.6)

        edges = m.VGroup(*[
            m.Line(where(a), where(b), buff=0.2, color=TEAL, stroke_width=3)
            for a, b in PAIRS if a < b
        ])
        symmetric = words("simétrica: si va, también vuelve", size=30, color=TEAL).move_to([3.4, 0.8, 0])
        self.play(m.Create(edges), m.FadeIn(symmetric))
        self.wait(1.6)

        triangle = m.Polygon(where(1), where(2), where(3), stroke_width=0, fill_color=AMBER, fill_opacity=0.25).set_z_index(-1)
        transitive = words("transitiva: dos pasos se pueden hacer en uno", size=30, color=AMBER).move_to([3.4, 0.0, 0])
        self.play(m.FadeIn(triangle), m.FadeIn(transitive))
        self.wait(2)

        verdict = words("Es de equivalencia: parte el conjunto en clases", size=34).to_edge(m.UP, buff=0.6)
        blob_a = m.RoundedRectangle(width=3.5, height=3.3, corner_radius=0.6, color=GREEN, stroke_width=3).move_to([-3.4, 0.15, 0])
        blob_b = m.Circle(radius=0.85, color=GREEN, stroke_width=3).move_to(where(4))
        self.play(m.Transform(title, verdict), m.Create(blob_a), m.Create(blob_b))
        classes = tex(r"\{1, 2, 3\} \qquad \{4\}", size=44, color=GREEN).move_to([3.4, -1.6, 0])
        self.play(m.Write(classes))
        self.wait(4)
