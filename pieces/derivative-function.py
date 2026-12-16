import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

MIDDLE, WIDE = -3.5, 1.3
HIGH, LOW = 1.05, -2.05
HIGH_UNIT, LOW_UNIT = 1.0, 0.42


def upper(x, y):
    return [MIDDLE + WIDE * x, HIGH + HIGH_UNIT * y, 0]


def lower(x, y):
    return [MIDDLE + WIDE * x, LOW + LOW_UNIT * y, 0]


def trace(place, g, low, high, color):
    return m.VMobject(color=color, stroke_width=6).set_points_as_corners([place(low + (high - low) * k / 160, g(low + (high - low) * k / 160)) for k in range(161)]).set_z_index(3)


class Room(Piece):
    def construct(self):
        title = words("La pendiente de cada punto, en otra gráfica", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        top = m.VGroup(m.Line(upper(-2.3, 0), upper(2.3, 0), color=MUTED, stroke_width=2), m.Line(upper(0, -1.1), upper(0, 1.4), color=MUTED, stroke_width=2))
        below = m.VGroup(m.Line(lower(-2.3, 0), lower(2.3, 0), color=MUTED, stroke_width=2), m.Line(lower(0, -2), lower(0, 3.4), color=MUTED, stroke_width=2))
        f, slope = (lambda x: x ** 3 / 3 - x), (lambda x: x * x - 1)
        curve = trace(upper, f, -2.1, 2.1, BLUE)
        one = tex(r"f(x) = \frac{x^3}{3} - x", size=44, color=BLUE).move_to([3.8, 1.9, 0])
        two = tex("f'(x) = x^2 - 1", size=44, color=AMBER).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(title), m.FadeIn(top), m.FadeIn(below), m.FadeIn(one))
        self.play(m.Create(curve), run_time=1.2)
        x = m.ValueTracker(-2.1)
        now = x.get_value

        def lean():
            s = slope(now()) * HIGH_UNIT / WIDE
            reach = 0.75 / math.hypot(1, s)
            c = upper(now(), f(now()))
            return m.Line([c[0] - reach, c[1] - reach * s, 0], [c[0] + reach, c[1] + reach * s, 0], color=AMBER, stroke_width=6).set_z_index(4)

        tangent = m.always_redraw(lean)
        path = m.always_redraw(lambda: trace(lower, slope, -2.1, max(now(), -2.09), AMBER))
        dots = [m.always_redraw(lambda: m.Dot(upper(now(), f(now())), radius=0.1, color=INK).set_z_index(6)), m.always_redraw(lambda: m.Dot(lower(now(), slope(now())), radius=0.1, color=INK).set_z_index(6))]
        link = m.always_redraw(lambda: m.DashedLine(upper(now(), f(now())), lower(now(), slope(now())), color=DIM, stroke_width=2))
        value = m.always_redraw(lambda: m.VGroup(words("pendiente", size=30, color=AMBER), m.DecimalNumber(slope(now()), num_decimal_places=2, include_sign=True, font_size=46, color=AMBER)
                                                 ).arrange(m.RIGHT, buff=0.3).move_to([3.8, 0.2, 0]))
        self.play(*[m.FadeIn(part) for part in (tangent, path, *dots, link, value)], m.FadeIn(two))
        self.play(x.animate.set_value(-1), run_time=1.8, rate_func=m.linear)
        flat = words("en la cima y en el valle, $f' = 0$", size=28, color=MUTED).move_to([3.8, -0.5, 0])
        self.play(m.FadeIn(flat))
        self.play(x.animate.set_value(1), run_time=2.8, rate_func=m.linear)
        self.wait(0.5)
        self.play(x.animate.set_value(2.1), run_time=1.8, rate_func=m.linear)
        self.wait(0.6)
        gone = [curve, tangent, path, *dots, link, value, one, two, flat]
        self.play(*[m.FadeOut(part) for part in gone], run_time=0.6)
        vee = m.VGroup(m.Line(upper(-1.3, 1.3), upper(0, 0), color=BLUE, stroke_width=6), m.Line(upper(0, 0), upper(1.3, 1.3), color=BLUE, stroke_width=6)).set_z_index(3)
        sharp = tex(r"g(x) = \lvert x \rvert", size=48, color=BLUE).move_to([3.8, 1.9, 0])
        steps = m.VGroup(m.Line(lower(-2.1, -1), lower(0, -1), color=AMBER, stroke_width=6), m.Line(lower(0, 1), lower(2.1, 1), color=AMBER, stroke_width=6)).set_z_index(3)
        holes = m.VGroup(*[m.Circle(radius=0.11, color=AMBER, stroke_width=4, fill_color="#000000", fill_opacity=1).move_to(lower(0, s)) for s in (-1, 1)]).set_z_index(5)
        sides = m.VGroup(words("por la izquierda, pendiente $-1$", size=30, color=AMBER).move_to([3.8, 0.8, 0]), words("por la derecha, pendiente $+1$", size=30, color=AMBER).move_to([3.8, 0.2, 0]))
        self.play(m.Create(vee), m.FadeIn(sharp))
        self.play(m.Create(steps[0]), m.FadeIn(sides[0]))
        self.play(m.Create(steps[1]), m.FadeIn(sides[1]))
        corner = words("en la esquina no hay derivada", size=32, color=RED).move_to([3.8, -0.8, 0])
        self.play(m.FadeIn(holes), m.FadeIn(corner), m.FadeIn(m.Dot(upper(0, 0), radius=0.12, color=RED).set_z_index(6)))
        self.wait(1.2)
        end = words("La derivada es otra función: guarda la pendiente de cada punto", size=35).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
