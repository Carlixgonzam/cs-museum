import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, INK

LEFT, WIDE = -4.7, 2.3
HIGH, HIGH_UNIT = 0.35, 1.15
LOW, LOW_UNIT = -2.1, 1.5
STOP = 0.8


def upper(x, y):
    return [LEFT + WIDE * x, HIGH + HIGH_UNIT * y, 0]


def lower(x, y):
    return [LEFT + WIDE * x, LOW + LOW_UNIT * y, 0]


def simple(x, top):
    return sum((-x) ** k for k in range(top))


def summed(x, top):
    return sum((-1) ** k * x ** (k + 1) / (k + 1) for k in range(top))


def trace(place, f, floor, roof, color, width=4):
    marks = [-0.7 + 1.9 * k / 240 for k in range(241)]
    return m.VMobject(color=color, stroke_width=width).set_points_as_corners([place(x, f(x)) for x in marks if floor <= f(x) <= roof])


def pool(f, color):
    marks = [STOP * k / 60 for k in range(61)]
    return m.Polygon(upper(0, 0), *[upper(x, f(x)) for x in marks], upper(STOP, 0), color=color, fill_color=color, fill_opacity=0.4, stroke_width=0)


class Room(Piece):
    def construct(self):
        title = words("Integrar una serie término a término", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(upper(-0.75, 0), upper(1.3, 0), color=MUTED, stroke_width=2), m.Line(upper(0, 0), upper(0, 2.2), color=MUTED, stroke_width=2))
        below = m.VGroup(m.Line(lower(-0.75, 0), lower(1.3, 0), color=MUTED, stroke_width=2), m.Line(lower(0, -0.85), lower(0, 1.1), color=MUTED, stroke_width=2))
        first = tex(r"\frac{1}{1 + x} = 1 - x + x^2 - x^3 + \cdots", size=42).move_to([3.8, 1.9, 0])
        known = words("geométrica de razón $-x$, para $\\lvert x \\rvert < 1$", size=28, color=MUTED).move_to([3.8, 1.15, 0])
        goal = trace(upper, lambda x: 1 / (1 + x), 0, 2.2, INK, 6)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(first))
        self.play(m.Create(goal), m.FadeIn(known))
        second = tex(r"\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \cdots", size=36).move_to([3.8, 0.1, 0])
        each = words("cada término se integra por separado", size=28, color=MUTED).move_to([3.8, -0.65, 0])
        target = trace(lower, lambda x: math.log(1 + x), -0.85, 1.1, INK, 6)
        self.play(m.FadeIn(below), m.FadeIn(second))
        self.play(m.Create(target), m.FadeIn(each))
        link = m.DashedLine(upper(STOP, 0), lower(STOP, 0), color=DIM, stroke_width=2)
        same = words("el área de arriba es la altura de abajo", size=28, color=AMBER).move_to([3.8, -1.35, 0])
        self.play(m.FadeIn(link), m.FadeIn(same))
        shown = None
        for top, color in ((1, RED), (2, ORANGE), (3, AMBER), (5, GREEN), (9, TEAL), (17, BLUE)):
            area = pool(lambda x: simple(x, top), color)
            curve = trace(upper, lambda x: simple(x, top), 0, 2.2, color).set_z_index(3)
            lifted = trace(lower, lambda x: summed(x, top), -0.85, 1.1, color).set_z_index(3)
            stem = m.Line(lower(STOP, 0), lower(STOP, summed(STOP, top)), color=color, stroke_width=7).set_z_index(4)
            dot = m.Dot(lower(STOP, summed(STOP, top)), radius=0.09, color=INK).set_z_index(5)
            name = words("1 término" if top == 1 else f"{top} términos", size=30, color=color).move_to([2.6, -2.15, 0])
            value = tex(f"{summed(STOP, top):.4f}", size=46, color=color).move_to([4.9, -2.15, 0])
            fresh = m.VGroup(area, curve, lifted, stem, dot)
            if shown:
                self.play(m.ReplacementTransform(shown[0], fresh), m.FadeOut(shown[1], run_time=0.25), m.FadeIn(name), m.FadeIn(value), run_time=0.8)
            else:
                self.play(m.FadeIn(fresh), m.FadeIn(name), m.FadeIn(value), run_time=0.8)
            shown = (fresh, m.VGroup(name, value))
            self.wait(0.5)
        exact = tex(rf"\ln(1.8) \approx {math.log(1.8):.4f}", size=42, color=GREEN).move_to([3.8, -2.95, 0])
        self.play(m.FadeIn(exact))
        self.wait(0.8)
        end = words("Dentro del intervalo, una serie se deriva y se integra como un polinomio", size=33).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
