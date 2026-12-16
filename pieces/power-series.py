import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, INK

MIDDLE, LOW, WIDE, TALL = -3.5, -1.0, 1.7, 0.85


def at(x, y):
    return [MIDDLE + WIDE * x, LOW + TALL * y, 0]


def partial(x, top):
    return sum(x ** n / n for n in range(1, top + 1))


def drawn(top, color):
    points = []
    for k in range(-400, 401):
        x = 1.7 * k / 400
        y = partial(x, top)
        if -2.3 <= y <= 4:
            points.append((x, y))
    runs, run = [], []
    for spot in points:
        if run and spot[0] - run[-1][0] > 0.01:
            runs.append(run)
            run = []
        run.append(spot)
    runs.append(run)
    longest = max(runs, key=len)
    return m.VMobject(color=color, stroke_width=4).set_points_as_corners([at(*spot) for spot in longest]).set_z_index(4)


class Room(Piece):
    def construct(self):
        title = words("Un polinomio que no termina", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-1.8, 0), at(1.8, 0), color=MUTED, stroke_width=2), m.Line(at(0, -2.4), at(0, 4.1), color=MUTED, stroke_width=2),
                        *[m.Line(at(x, -0.12), at(x, 0.12), color=MUTED, stroke_width=2) for x in (-1, 1)],
                        tex("-1", size=30, color=MUTED).move_to(at(-0.78, 0.32)), tex("1", size=30, color=MUTED).move_to(at(1.14, -0.35)))
        rule = tex(r"\sum_{n=1}^{\infty} \frac{x^n}{n}", r"= x + \frac{x^2}{2} + \frac{x^3}{3} + \cdots", size=42).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        shown = label = None
        for top, color in ((1, RED), (2, ORANGE), (4, AMBER), (8, GREEN), (16, TEAL), (40, BLUE)):
            curve = drawn(top, color)
            name = words("1 término" if top == 1 else f"{top} términos", size=32, color=color).move_to([3.8, 0.85, 0])
            if shown:
                self.play(m.ReplacementTransform(shown, curve), m.FadeOut(label, run_time=0.3), m.FadeIn(name), run_time=0.9)
            else:
                self.play(m.Create(curve), m.FadeIn(name), run_time=0.9)
            shown, label = curve, name
            self.wait(0.3)
        ratio = tex(r"\frac{\lvert x \rvert^{n+1} / (n+1)}{\lvert x \rvert^n / n} \longrightarrow \lvert x \rvert", size=42).move_to([3.8, -0.1, 0])
        self.play(m.FadeIn(ratio))
        band = m.Polygon(at(-1, -2.3), at(1, -2.3), at(1, 4), at(-1, 4), color=GREEN, fill_color=GREEN, fill_opacity=0.14, stroke_width=0)
        walls = m.VGroup(*[m.DashedLine(at(x, -2.3), at(x, 4), color=GREEN, stroke_width=2) for x in (-1, 1)])
        inside = words("converge si $\\lvert x \\rvert < 1$", size=30, color=GREEN).move_to([3.8, -0.95, 0])
        self.play(m.FadeIn(band), m.FadeIn(walls), m.FadeIn(inside))
        self.wait(0.6)
        goal = m.VMobject(color=INK, stroke_width=4).set_points_as_corners(
            [at(x, -math.log(1 - x)) for x in [-1 + 1.98 * k / 160 for k in range(161)] if -math.log(1 - x) <= 4]).set_z_index(5)
        sum_up = tex(r"= -\ln(1 - x)", size=40).move_to([3.8, -1.55, 0])
        self.play(m.Create(goal), m.FadeIn(sum_up), run_time=1.4)
        closed = m.Dot(at(-1, 0), radius=0.11, color=GREEN).set_z_index(6)
        opened = m.Circle(radius=0.11, color=RED, stroke_width=4, fill_color="#000000", fill_opacity=1).move_to(at(1, 0)).set_z_index(6)
        one = words("$x = -1$: alternante, converge", size=30, color=GREEN).move_to([3.8, -2.3, 0])
        two = words("$x = 1$: armónica, diverge", size=30, color=RED).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(closed), m.FadeIn(one))
        self.play(m.FadeIn(opened), m.FadeIn(two))
        self.wait(1)
        end = words("Converge en un intervalo, y los extremos se revisan aparte", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
