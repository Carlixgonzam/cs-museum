import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, MIDDLE, WIDE, TALL = -6.1, -0.9, 5.2, 0.36


def f(x):
    return x ** 3 - x - 1


class Room(Piece):
    def construct(self):
        title = words("Tres maneras de romperse", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title))
        breaks = m.VGroup()
        shapes = (("hueco", -4.4, BLUE), ("salto", 0, AMBER), ("se va al infinito", 4.4, RED))
        for k, (name, x, color) in enumerate(shapes):
            def at(u, v, x=x):
                return [x + 1.5 * u, -0.2 + 1.4 * v, 0]

            frame = m.VGroup(m.Line(at(-1.1, -1), at(1.1, -1), color=MUTED, stroke_width=2), m.DashedLine(at(0, -1), at(0, 1.2), color=DIM, stroke_width=2),
                             tex("a", size=32, color=MUTED).move_to(at(0, -1.2)), words(name, size=32, color=color).move_to(at(0, -1.75)))
            if k == 0:
                bend = m.VMobject(color=color, stroke_width=6).set_points_as_corners([at(-1 + j / 40, 0.35 * math.sin(1.4 * (-1 + j / 40)) + 0.2) for j in range(81)])
                parts = [bend, m.Circle(radius=0.12, color=color, stroke_width=4, fill_color="#000000", fill_opacity=1).move_to(at(0, 0.2)), m.Dot(at(0, -0.45), radius=0.12, color=color)]
            elif k == 1:
                low = m.Line(at(-1, -0.6), at(0, -0.25), color=color, stroke_width=6)
                high = m.Line(at(0, 0.45), at(1, 0.9), color=color, stroke_width=6)
                parts = [low, high, m.Circle(radius=0.12, color=color, stroke_width=4, fill_color="#000000", fill_opacity=1).move_to(at(0, -0.25)), m.Dot(at(0, 0.45), radius=0.12, color=color)]
            else:
                wing = [0.09 + 0.91 * j / 60 for j in range(61)]
                parts = [m.VMobject(color=color, stroke_width=6).set_points_as_corners([at(s * u, 0.19 / u - 0.95) for u in wing]) for s in (-1, 1)]
            self.play(m.FadeIn(frame), run_time=0.35)
            self.play(*[m.Create(part) if isinstance(part, m.VMobject) and not isinstance(part, (m.Dot, m.Circle)) else m.FadeIn(part) for part in parts], run_time=0.9)
            breaks.add(frame, *parts)
        rule = m.VGroup(words("continua en $a$:", size=32, color=GREEN), tex(r"\lim_{x \to a} f(x) = f(a)", size=46, color=GREEN)).arrange(m.RIGHT, buff=0.4).move_to([0, 2.25, 0])
        self.play(m.FadeIn(rule))
        self.wait(1.2)
        second = words("Sin romperse, no puede saltarse el cero", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(breaks), m.FadeOut(rule), m.FadeOut(title), m.FadeIn(second))

        def at(x, y):
            return [LEFT + WIDE * (x - 1), MIDDLE + TALL * y, 0]

        axes = m.VGroup(m.Line(at(0.97, 0), at(2.06, 0), color=MUTED, stroke_width=2), tex("1", size=30, color=MUTED).move_to(at(1, 0.85)), tex("2", size=30, color=MUTED).move_to(at(2, -0.85)))
        curve = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(1 + k / 100, f(1 + k / 100)) for k in range(101)]).set_z_index(3)
        formula = tex("f(x) = x^3 - x - 1", size=46, color=BLUE).move_to([3.8, 1.9, 0])
        ends = tex(r"f(1) = -1 < 0, \quad f(2) = 5 > 0", size=40).move_to([3.8, 1.1, 0])
        dots = m.VGroup(m.Dot(at(1, -1), radius=0.11, color=RED), m.Dot(at(2, 5), radius=0.11, color=GREEN)).set_z_index(5)
        self.play(m.FadeIn(axes), m.FadeIn(formula), m.FadeIn(dots), m.FadeIn(ends))
        self.play(m.Create(curve), run_time=1.1)
        some = words("en algún punto del medio vale cero: ¿en cuál?", size=28, color=MUTED).move_to([3.8, 0.35, 0])
        halve = words("se parte en dos y queda la mitad con el cero", size=28, color=AMBER).move_to([3.8, -0.3, 0])
        self.play(m.FadeIn(some))
        self.play(m.FadeIn(halve))
        low, high = 1.0, 2.0

        def band(a, b):
            return m.Polygon(at(a, -2), at(b, -2), at(b, 5.4), at(a, 5.4), color=AMBER, fill_color=AMBER, fill_opacity=0.2, stroke_width=2)

        def report(a, b):
            return tex(f"{a:.4f} < c < {b:.4f}", size=46, color=AMBER).move_to([3.8, -1.2, 0])

        zone, text = band(low, high), report(low, high)
        self.play(m.FadeIn(zone), m.FadeIn(text))
        for k in range(9):
            half = (low + high) / 2
            if f(half) < 0:
                low = half
            else:
                high = half
            fresh, line = band(low, high), report(low, high)
            self.play(m.Transform(zone, fresh), m.FadeOut(text, run_time=0.15), m.FadeIn(line), run_time=0.6 if k < 4 else 0.35)
            text = line
            self.wait(0.25 if k < 4 else 0.08)
        root = tex(r"c \approx 1.3247", size=48, color=GREEN).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(root), m.FadeIn(m.Dot(at(1.3247, 0), radius=0.11, color=INK).set_z_index(6)))
        self.wait(1)
        end = words("Una función continua pasa por todos los valores intermedios", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(second), m.FadeIn(end))
        self.wait(3)
