import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, WIDE = -6.1, 0.82
HIGH, HIGH_UNIT = 0.55, 0.95
LOW, LOW_UNIT = -3.1, 0.47
TURN = 2 * math.pi


def upper(x, y):
    return [LEFT + WIDE * x, HIGH + HIGH_UNIT * y, 0]


def lower(x, y):
    return [LEFT + WIDE * x, LOW + LOW_UNIT * y, 0]


def f(x):
    return 1 + math.cos(x)


def gathered(x):
    return x + math.sin(x)


def region(low, high, color, opacity):
    marks = [low + (high - low) * k / 80 for k in range(81)]
    return m.Polygon(upper(low, 0), *[upper(x, f(x)) for x in marks], upper(high, 0), color=color, fill_color=color, fill_opacity=opacity, stroke_width=0)


class Room(Piece):
    def construct(self):
        title = words("Un área que va creciendo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(upper(0, 0), upper(6.6, 0), color=MUTED, stroke_width=2), m.Line(upper(0, 0), upper(0, 2.25), color=MUTED, stroke_width=2))
        below = m.VGroup(m.Line(lower(0, 0), lower(6.6, 0), color=MUTED, stroke_width=2), m.Line(lower(0, 0), lower(0, 6.6), color=MUTED, stroke_width=2))
        curve = m.VMobject(color=BLUE, stroke_width=5).set_points_as_corners([upper(TURN * k / 150, f(TURN * k / 150)) for k in range(151)]).set_z_index(4)
        rule = tex("f(x) = 1 + \\cos x", size=44, color=BLUE).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.Create(curve), run_time=1.2)
        x = m.ValueTracker(0.02)
        now = x.get_value
        pool = m.always_redraw(lambda: region(0, now(), GREEN, 0.4))
        wall = m.always_redraw(lambda: m.Line(upper(now(), 0), upper(now(), f(now())), color=AMBER, stroke_width=7).set_z_index(5))
        trail = m.always_redraw(lambda: m.VMobject(color=GREEN, stroke_width=5).set_points_as_corners([lower(now() * k / 120, gathered(now() * k / 120)) for k in range(121)]).set_z_index(3))

        def lean():
            slope = f(now())
            reach = 0.95 / math.hypot(1, slope * LOW_UNIT / WIDE)
            return m.Line(lower(now() - reach, gathered(now()) - reach * slope), lower(now() + reach, gathered(now()) + reach * slope), color=AMBER, stroke_width=5).set_z_index(4)

        tangent = m.always_redraw(lean)
        dot = m.always_redraw(lambda: m.Dot(lower(now(), gathered(now())), radius=0.1, color=INK).set_z_index(6))
        stored = tex(r"A(x) = \int_0^x f(t)\, dt", size=44, color=GREEN).move_to([3.8, 1.05, 0])
        self.play(m.FadeIn(pool), m.FadeIn(wall), m.FadeIn(stored), m.FadeIn(below), m.FadeIn(trail), m.FadeIn(dot), m.FadeIn(tangent))
        tall = words("altura arriba", size=28, color=AMBER).move_to([2.4, 0.2, 0])
        steep = words("pendiente abajo", size=28, color=AMBER).move_to([5.2, 0.2, 0])
        one = m.always_redraw(lambda: m.DecimalNumber(f(now()), num_decimal_places=2, font_size=46, color=AMBER).move_to([2.4, -0.3, 0]))
        two = m.always_redraw(lambda: m.DecimalNumber(f(now()), num_decimal_places=2, font_size=46, color=AMBER).move_to([5.2, -0.3, 0]))
        same = tex("=", size=46, color=AMBER).move_to([3.8, -0.3, 0])
        self.play(*[m.FadeIn(part) for part in (tall, steep, one, two, same)])
        self.play(x.animate.set_value(math.pi), run_time=3.6, rate_func=m.linear)
        flat = words("sin altura, el área deja de crecer", size=28, color=MUTED).move_to([3.8, -0.95, 0])
        self.play(m.FadeIn(flat))
        self.wait(0.8)
        self.play(x.animate.set_value(TURN), run_time=3.6, rate_func=m.linear)
        grows = tex("A'(x) = f(x)", size=50, color=AMBER).move_to([3.8, -1.75, 0])
        self.play(m.FadeIn(grows))
        self.wait(0.5)
        result = tex(r"\int_0^{2\pi} f(x)\, dx = \Big[x + \sin x\Big]_0^{2\pi} = 2\pi", size=38, color=GREEN).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(result))
        self.wait(1.2)
        end = words("Derivar el área devuelve la curva: integrar y derivar son inversas", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
