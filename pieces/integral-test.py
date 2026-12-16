import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -6.4, -2.6, 0.58, 4.3


def at(x, y):
    return [LEFT + WIDE * x, LOW + TALL * y, 0]


def bar(left, height, color):
    return m.Polygon(at(left, 0), at(left + 1, 0), at(left + 1, height), at(left, height), color=color, fill_color=color, fill_opacity=0.45, stroke_width=2)


def under(f, low, high, color):
    marks = [low + (high - low) * k / 100 for k in range(101)]
    return m.Polygon(at(low, 0), *[at(x, f(x)) for x in marks], at(high, 0), color=color, fill_color=color, fill_opacity=0.5, stroke_width=0)


def line(f, color):
    return m.VMobject(color=color, stroke_width=5).set_points_as_corners([at(1 + 8.4 * k / 120, f(1 + 8.4 * k / 120)) for k in range(121)]).set_z_index(5)


class Room(Piece):
    def construct(self):
        title = words("Una suma comparada con un área", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(9.6, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 1.1), color=MUTED, stroke_width=2))
        for n in range(1, 10):
            axes.add(tex(str(n), size=26, color=MUTED).move_to(at(n, -0.06)))
        slow = lambda x: 1 / x
        curve = line(slow, INK)
        rule = tex(r"\sum \frac{1}{n}", size=46, color=RED).move_to([2.7, 2.0, 0])
        smooth = tex(r"\int_1^\infty \frac{dx}{x}", size=46, color=BLUE).move_to([5.0, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        bars = m.VGroup(*[bar(n, 1 / n, RED) for n in range(1, 9)])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in bars], lag_ratio=0.25), run_time=1.6)
        area = under(slow, 1, 9, BLUE)
        self.play(m.Create(curve), m.FadeIn(smooth), run_time=1)
        self.play(m.FadeIn(area))
        over = words("las barras tapan toda el área", size=28, color=MUTED).move_to([3.8, 1.0, 0])
        lost = tex(r"\int_1^\infty \frac{dx}{x} = \infty \ \Rightarrow \ \sum \frac{1}{n} = \infty", size=40, color=RED).move_to([3.8, 0.1, 0])
        self.play(m.FadeIn(over))
        self.play(m.FadeIn(lost))
        self.wait(1)

        fast = lambda x: 1 / x ** 2
        thin = line(fast, INK)
        low_bars = m.VGroup(*[bar(n, 1 / n ** 2, GREEN) for n in range(1, 9)])
        self.play(m.FadeOut(area), m.Transform(curve, thin), m.Transform(bars, low_bars), m.FadeOut(rule), m.FadeOut(smooth),
                  m.VGroup(over, lost).animate.shift([0, 1.1, 0]), run_time=1.6)
        second = words("con $1/n^2$, las barras se corren a la izquierda", size=28, color=MUTED).move_to([3.8, 0.0, 0])
        moved = m.VGroup(*[bar(n - 1, 1 / n ** 2, GREEN) for n in range(1, 9)])
        self.play(m.FadeIn(second))
        self.play(m.Transform(bars, moved), run_time=1.4)
        pool = under(fast, 1, 9.4, BLUE)
        self.play(m.FadeIn(pool))
        fit = words("desde la segunda, caben debajo de la curva", size=28, color=MUTED).move_to([3.8, -0.55, 0])
        self.play(m.FadeIn(fit))
        win = tex(r"\sum_{n=1}^{\infty} \frac{1}{n^2} \le 1 + \int_1^\infty \frac{dx}{x^2} = 2", size=42, color=GREEN).move_to([3.8, -1.7, 0])
        self.play(m.FadeIn(win))
        self.wait(1.2)
        need = words("$f$ debe ser continua, positiva y decreciente", size=28, color=MUTED).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(need))
        end = words("La serie y la integral convergen las dos o divergen las dos", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
