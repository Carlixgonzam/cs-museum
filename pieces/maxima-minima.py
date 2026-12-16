import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, MIDDLE, WIDE, TALL = -5.2, -0.95, 1.08, 0.072


def at(x, y):
    return [LEFT + WIDE * x, MIDDLE + TALL * y, 0]


def f(x):
    return 3 * x ** 4 - 16 * x ** 3 + 18 * x ** 2


def slope(x):
    return 12 * x * (x - 1) * (x - 3)


class Room(Piece):
    def construct(self):
        title = words("Los candidatos a ser el más alto y el más bajo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-1.2, 0), at(4.3, 0), color=MUTED, stroke_width=2))
        for value in (-1, 1, 2, 3, 4):
            axes.add(m.Line([at(value, 0)[0], MIDDLE - 0.07, 0], [at(value, 0)[0], MIDDLE + 0.07, 0], color=MUTED, stroke_width=2),
                     tex(str(value), size=26, color=MUTED).move_to([at(value, 0)[0], MIDDLE + (0.3 if value == 3 else -0.3), 0]))
        curve = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(-1 + 5 * k / 200, f(-1 + 5 * k / 200)) for k in range(201)]).set_z_index(2)
        rule = tex("f(x) = 3x^4 - 16x^3 + 18x^2", size=40, color=BLUE).move_to([3.8, 2.15, 0])
        span = tex(r"-1 \le x \le 4", size=38, color=MUTED).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule), m.FadeIn(span))
        self.play(m.Create(curve), run_time=1.4)
        x = m.ValueTracker(-1)
        now = x.get_value

        def lean():
            s = slope(now()) * TALL / WIDE
            reach = 0.65 / math.hypot(1, s)
            c = at(now(), f(now()))
            flat = abs(s) < 0.02
            return m.Line([c[0] - reach, c[1] - reach * s, 0], [c[0] + reach, c[1] + reach * s, 0], color=GREEN if flat else AMBER, stroke_width=6).set_z_index(4)

        tangent = m.always_redraw(lean)
        zero = tex("f'(x) = 12x(x - 1)(x - 3) = 0", size=38, color=GREEN).move_to([3.8, 0.8, 0])
        heads = m.VGroup(tex("x", size=36, color=MUTED).move_to([2.2, 0.1, 0]), tex("f(x)", size=36, color=MUTED).move_to([3.7, 0.1, 0]))
        self.play(m.FadeIn(tangent), m.FadeIn(zero), m.FadeIn(heads))
        levels = {-1: -0.4, 0: -0.95, 1: -1.5, 3: -2.05, 4: -2.6}
        rows = {}
        for value in (-1, 0, 1, 3, 4):
            if value > -1:
                self.play(x.animate.set_value(value), run_time=1.5 if value != 3 else 1.9)
            kind = "punta" if value in (-1, 4) else "$f' = 0$"
            color = AMBER if value in (-1, 4) else GREEN
            rows[value] = m.VGroup(tex(str(value), size=38).move_to([2.2, levels[value], 0]), tex(str(round(f(value))), size=38).move_to([3.7, levels[value], 0]), words(kind, size=28, color=color).move_to([5.4, levels[value], 0]))
            self.play(m.FadeIn(rows[value]), m.FadeIn(m.Dot(at(value, f(value)), radius=0.11, color=color).set_z_index(6)), run_time=0.5)
        self.play(m.FadeOut(tangent), run_time=0.3)
        high = m.Rectangle(width=4.7, height=0.52, color=RED).move_to([3.95, levels[-1], 0])
        low = m.Rectangle(width=4.7, height=0.52, color=BLUE).move_to([3.95, levels[3], 0])
        most = words("máximo", size=30, color=RED).move_to([at(-1, 0)[0] + 1.05, at(0, 37)[1] - 0.1, 0])
        least = words("mínimo", size=30, color=BLUE).move_to([at(3, 0)[0], at(0, -27)[1] - 0.38, 0])
        self.play(m.Create(high), m.FadeIn(most))
        self.play(m.Create(low), m.FadeIn(least))
        self.wait(0.6)
        care = words("ojo: $x^3$ tiene $f'(0) = 0$ y ahí no hay extremo", size=28, color=MUTED).move_to([3.8, -3.25, 0])
        self.play(m.FadeIn(care))
        self.wait(1.2)
        end = words("Se comparan los puntos críticos y las dos puntas del intervalo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
