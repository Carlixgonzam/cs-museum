import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, PURPLE, INK

COLUMNS = (-4.6, 0, 4.6)
ROWS = (1.35, -1.75)
WIDE, TALL = 1.35, 0.85

SHOWN = (
    ("y = x", "lineal", "la carrera de un taxi", BLUE, lambda x: x, 0, 1, 0, 1),
    ("y = x^2", "cuadrática", "la altura de una pelota", GREEN, lambda x: x * x, -1, 1, 0, 1),
    ("y = x^3", "cúbica", "el volumen de un cubo", TEAL, lambda x: x ** 3, -1, 1, -1, 1),
    (r"y = \sqrt{x}", "raíz", "el período de un péndulo", AMBER, math.sqrt, 0, 4, 0, 2),
    (r"y = \frac{1}{x}", "recíproca", "el tiempo según la velocidad", ORANGE, lambda x: 1 / x, 0.25, 4, 0, 4),
    (r"y = \sin x", "seno", "la marea", RED, math.sin, 0, 4 * math.pi, -1, 1),
)


class Room(Piece):
    def construct(self):
        title = words("Seis curvas para reconocer de lejos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title))
        curves, stories = [], []
        for k, (formula, kind, story, color, f, low, high, floor, roof) in enumerate(SHOWN):
            x, y = COLUMNS[k % 3] - 0.55, ROWS[k // 3]

            def at(u, v, x=x, y=y, low=low, high=high, floor=floor, roof=roof):
                return [x - WIDE + 2 * WIDE * (u - low) / (high - low), y - TALL + 2 * TALL * (v - floor) / (roof - floor), 0]

            begin = 0 if k == 4 else low
            axes = m.VGroup(m.Line(at(begin, 0), at(high, 0), color=MUTED, stroke_width=2), m.Line(at(0, floor), at(0, roof), color=MUTED, stroke_width=2))
            curve = m.VMobject(color=color, stroke_width=6).set_points_as_corners([at(low + (high - low) * j / 160, f(low + (high - low) * j / 160)) for j in range(161)]).set_z_index(3)
            name = tex(formula, size=31, color=color).move_to([x + WIDE + 0.85, y + 0.3, 0])
            label = words(kind, size=24, color=color).move_to([x + WIDE + 0.85, y - 0.35, 0])
            use = words(story, size=26, color=MUTED).move_to([x + 0.35, y - TALL - 0.35, 0])
            self.play(m.FadeIn(axes), m.FadeIn(name), m.FadeIn(label), run_time=0.4)
            self.play(m.Create(curve), run_time=1.3)
            curves.append(curve)
            stories.append(use)
        self.wait(0.4)
        for curve, use in zip(curves, stories):
            self.play(m.FadeIn(use), curve.animate.set_stroke(width=9), run_time=0.45)
            self.play(curve.animate.set_stroke(width=6), run_time=0.45)
        self.wait(1)
        end = words("Cada fenómeno pide una forma, y la forma sugiere la fórmula", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
