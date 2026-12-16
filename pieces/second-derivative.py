import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, MIDDLE, WIDE, TALL = -4.95, 0.75, 1.12, 0.098


def at(x, y):
    return [LEFT + WIDE * x, MIDDLE + TALL * y, 0]


def f(x):
    return x ** 4 - 4 * x ** 3


def slope(x):
    return 4 * x ** 3 - 12 * x ** 2


def bend(x):
    return 12 * x * (x - 2)


def road(low, high, color, width=7):
    return m.VMobject(color=color, stroke_width=width).set_points_as_corners([at(low + (high - low) * k / 100, f(low + (high - low) * k / 100)) for k in range(101)]).set_z_index(3)


class Room(Piece):
    def construct(self):
        title = words("Hacia dónde se dobla la curva", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-1.4, 0), at(4.5, 0), color=MUTED, stroke_width=2), m.Line(at(0, -28), at(0, 15), color=MUTED, stroke_width=2))
        for value in (2, 3, 4):
            axes.add(m.Line([at(value, 0)[0], MIDDLE - 0.07, 0], [at(value, 0)[0], MIDDLE + 0.07, 0], color=MUTED, stroke_width=2), tex(str(value), size=26, color=MUTED).move_to([at(value, 0)[0] + (0.2 if value == 4 else 0), MIDDLE + (-0.3 if value == 4 else 0.3), 0]))
        low, high = -1.25, 4.14
        base = road(low, high, DIM, 5).set_z_index(1)
        rule = tex("f(x) = x^4 - 4x^3", size=46, color=INK).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.Create(base), run_time=1.2)
        twice = tex(r"f''(x) = 12x(x - 2)", size=46, color=AMBER).move_to([3.8, 1.3, 0])
        self.play(m.FadeIn(twice))
        x = m.ValueTracker(low)
        now = x.get_value

        def tint(value):
            return GREEN if bend(value) >= 0 else RED

        def painted():
            group = m.VGroup()
            for a, b in ((low, 0), (0, 2), (2, high)):
                if now() > a + 0.01:
                    group.add(road(a, min(b, now()), tint((a + b) / 2)))
            return group.set_z_index(3)

        def lean():
            s = slope(now()) * TALL / WIDE
            reach = 0.95 / math.hypot(1, s)
            c = at(now(), f(now()))
            return m.Line([c[0] - reach, c[1] - reach * s, 0], [c[0] + reach, c[1] + reach * s, 0], color=INK, stroke_width=4).set_z_index(5)

        paint, tangent = m.always_redraw(painted), m.always_redraw(lean)
        dot = m.always_redraw(lambda: m.Dot(at(now(), f(now())), radius=0.1, color=INK).set_z_index(6))
        value = m.always_redraw(lambda: m.VGroup(tex("f'' =", size=42, color=tint(now())), m.DecimalNumber(bend(now()), num_decimal_places=1, include_sign=True, font_size=44, color=tint(now()))
                                                 ).arrange(m.RIGHT, buff=0.2).move_to([3.8, 0.55, 0]))
        ahead = m.always_redraw(lambda: road(min(now(), high - 0.001), high, DIM, 5))
        self.remove(base)
        self.add(ahead)
        self.play(m.FadeIn(paint), m.FadeIn(tangent), m.FadeIn(dot), m.FadeIn(value))
        up = m.VGroup(words("$f'' > 0$: se abre hacia arriba", size=30, color=GREEN).move_to([3.8, -0.3, 0]), words("la tangente queda por debajo", size=28, color=MUTED).move_to([3.8, -0.8, 0]))
        down = m.VGroup(words("$f'' < 0$: se abre hacia abajo", size=30, color=RED).move_to([3.8, -1.5, 0]), words("la tangente queda por encima", size=28, color=MUTED).move_to([3.8, -2.0, 0]))
        self.play(x.animate.set_value(-0.001), m.FadeIn(up), run_time=2, rate_func=m.linear)
        marks = []
        for spot in (0, 2):
            mark = m.Circle(radius=0.2, color=AMBER, stroke_width=5).move_to(at(spot, f(spot))).set_z_index(7)
            marks.append(mark)
        self.play(m.FadeIn(marks[0]), run_time=0.4)
        self.play(x.animate.set_value(1.999), m.FadeIn(down), run_time=3, rate_func=m.linear)
        turns = words("puntos de inflexión: $x = 0$ y $x = 2$", size=30, color=AMBER).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(marks[1]), m.FadeIn(turns), run_time=0.6)
        self.play(x.animate.set_value(3), run_time=1.8, rate_func=m.linear)
        valley = words("mínimo", size=30, color=GREEN).move_to([at(3, 0)[0], at(0, -27)[1] - 0.5, 0])
        self.play(m.FadeIn(valley), run_time=0.5)
        self.wait(0.6)
        self.play(x.animate.set_value(high), run_time=1.6, rate_func=m.linear)
        self.play(m.FadeOut(tangent), m.FadeOut(dot), m.FadeOut(value), run_time=0.4)
        test = words("$f'(3) = 0$ y $f''(3) = 36 > 0$: es un mínimo", size=28, color=MUTED).move_to([3.8, 0.5, 0])
        self.play(m.FadeIn(test))
        self.wait(1)
        end = words("$f'$ dice si sube o baja; $f''$, hacia dónde se dobla", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
