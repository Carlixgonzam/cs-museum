import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, WIDE = -6.2, 1.25
HIGH, HIGH_UNIT = 0.35, 0.95
LOW, LOW_UNIT = -3.2, 0.82


def upper(x, y):
    return [LEFT + WIDE * x, HIGH + HIGH_UNIT * y, 0]


def lower(x, u):
    return [LEFT + WIDE * x, LOW + LOW_UNIT * u, 0]


def straight(c):
    return lambda x: x - 1 + c * math.exp(-x)


def trace(place, f, end, color):
    return m.VMobject(color=color, stroke_width=5).set_points_as_corners([place(end * k / 80, f(end * k / 80)) for k in range(81)]).set_z_index(3)


class Room(Piece):
    def construct(self):
        title = words("Cambiar de variable para volverla lineal", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(upper(0, 0), upper(4.15, 0), color=MUTED, stroke_width=2), m.Line(upper(0, 0), upper(0, 2.7), color=MUTED, stroke_width=2),
                        tex("y", size=34, color=AMBER).move_to(upper(-0.2, 2.55)))
        below = m.VGroup(m.Line(lower(0, 0), lower(4.15, 0), color=MUTED, stroke_width=2), m.Line(lower(0, 0), lower(0, 3.2), color=MUTED, stroke_width=2),
                         tex("u", size=34, color=GREEN).move_to(lower(-0.2, 3.0)))
        rule = tex("y' - y = -x\\,", "y^2", size=50).move_to([3.8, 2.1, 0])
        rule[1].set_color(RED)
        spoil = words("el cuadrado impide que sea lineal", size=28, color=RED).move_to([3.8, 1.45, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.FadeIn(spoil))
        choice = tex(r"u = \frac{1}{y}", size=46, color=GREEN).move_to([2.2, 0.4, 0])
        slope = tex(r"u' = -\frac{y'}{y^2}", size=46, color=GREEN).move_to([5.1, 0.4, 0])
        far = m.ValueTracker(0.02)
        values = (1.5, 2, 3)
        tall = [m.always_redraw(lambda c=c: trace(upper, lambda x: 1 / straight(c)(x), far.get_value(), AMBER)) for c in values]
        plain = [m.always_redraw(lambda c=c: trace(lower, straight(c), far.get_value(), GREEN)) for c in values]
        self.play(m.FadeIn(choice), m.FadeIn(below))
        self.play(m.FadeIn(slope))
        self.play(*[m.FadeIn(part) for part in tall + plain], run_time=0.4)
        sweep = m.always_redraw(lambda: m.DashedLine(lower(far.get_value(), 0), upper(far.get_value(), 2.6), color=MUTED, stroke_width=2))
        dots = [m.always_redraw(lambda: m.Dot(upper(far.get_value(), 1 / straight(2)(far.get_value())), radius=0.1, color=INK).set_z_index(5)),
                m.always_redraw(lambda: m.Dot(lower(far.get_value(), straight(2)(far.get_value())), radius=0.1, color=INK).set_z_index(5))]
        high = m.always_redraw(lambda: m.DecimalNumber(1 / straight(2)(far.get_value()), num_decimal_places=2, font_size=44, color=AMBER).move_to([2.9, -0.7, 0]))
        deep = m.always_redraw(lambda: m.DecimalNumber(straight(2)(far.get_value()), num_decimal_places=2, font_size=44, color=GREEN).move_to([4.5, -0.7, 0]))
        signs = m.VGroup(tex(r"\times", size=40).move_to([3.7, -0.7, 0]), tex("= 1", size=44).move_to([5.45, -0.7, 0]))
        self.play(*[m.FadeIn(part) for part in (sweep, *dots, high, deep, signs)])
        self.play(far.animate.set_value(4), run_time=5, rate_func=m.linear)
        self.play(m.FadeOut(sweep), run_time=0.3)
        calm = tex("u' + u = x", size=48, color=GREEN).move_to([3.8, -1.6, 0])
        self.play(m.FadeIn(calm))
        limit = m.DashedLine(lower(1, 0), lower(4, 3), color=BLUE, stroke_width=3)
        self.play(m.FadeIn(limit))
        back = tex(r"u = x - 1 + C e^{-x}, \quad", r"y = \frac{1}{x - 1 + C e^{-x}}", size=34).move_to([3.8, -2.7, 0])
        back[0].set_color(GREEN)
        back[1].set_color(AMBER)
        self.play(m.FadeIn(back))
        self.wait(1)
        end = words("Se resuelve la ecuación lineal en $u$ y se regresa a $y$", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
